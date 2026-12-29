"""Fallingwater | Mill Run, Pennsylvania. Coordinates in metres.

Local axes follow the sheets: x right (upstream), y up the hill, z
up from the cut below the falls. Directions like "south" refer to the
HABS plan, not true north. Datum A is the finished main terrace.

Sheet 4 of HABS PA-5346 anchors x,y. Its scale bar, not the decorative
boundaries in the alternative drawings, sets the span. Sheets 2, 3, 7
and 10 constrain the guest wing, bolsters, chimneys and cantilevers.
Where redrawn upper plans disagree, the surveyed outline wins.
The section reproduced by AEC Daily, p. 13, has dimension strings for
the four deck levels. Small discrepancies between the printed dimensions
and line positions are expected. No original drawing is embedded here.
"""

INCH=.0254
FT=12*INCH
A=10.24
B=A+112*INCH
C=A+204.75*INCH
ROOF=A+295.375*INCH
LANDING=A-108.375*INCH
# Read from the measured section & site plan, with upper fall flowing west.
CHIMNEY=A+9.70
STREAM=LANDING-.359
POND=.788
FRONT=-7.958
MASTER=FRONT-6*FT
WIDTH=62*FT+8*INCH
LEFT=-WIDTH/2
RIGHT=WIDTH/2
GUEST=STREAM+42*FT

finishes.update({
    "ochre":("e5c594",.007,.644),"wax":("eed3a6",.017,.467),
    "tray":("e8ca9a",.009,.623),"ledge":("e5c396",.018,.581),
    "sunny":("f2d5a8",.013,.607),"overhang":("dfbd8e",.01,.667),
    "undercoat":("d5b486",.009,.743),"rack":("ca9f6c",.014,.693),
    "wet-wall":("b3906a",.014,.677),"groove":("745f48",.019,.738),
    "recess":("503e32",.003,.787),"joint":("81766a",.009,.844),
    "red":("843024",.186,.326),"edge":("a03d2c",.261,.379),
    "rust":("66241c",.202,.458),"putty":("4c2921",.157,.522),
    "scarlet":("952f1d",.268,.326),"copper":("8e6038",.77,.279),
    "tarnish":("46392a",.46,.477),"roof-lap":("8c7766",.19,.682),
    "roofcap":("b4865b",.337,.49),"ballast":("89827a",.011,.78),
    "mortar":("625a4d",.013,.923),"cleft":("484035",.01,.876),
    "deep":("39372c",.043,.908),"earth":("543f2d",0,.943),
    "blackwalnut":("57331f",.024,.442),"walnut":("7e4829",.04,.334),
    "satin":("995a35",.026,.382),"ply":("6d3f24",.035,.421),
    "pale-wood":("b97946",.02,.422),"endgrain":("563525",.028,.577),
    "slate":("655645",.016,.542),"cream":("eed9ba",.013,.57),
    "linen":("e7cfaf",.009,.841),"ebony":("352219",.05,.398),
})
# The gradient of the flagstones and quarry batches is shared by all floors.
WALL=("99876d","ae997e","8d806c","b8a88e","988c77","b7a07c","96836d","837b6c","a99881","958570","786f5d","b09f86")
FLAG=("716251","625545","786b5b","8d775e","6c6151","796047","746454","897663","84725b","675747")
BED=("686151","807768","5b584f","655e51","8b7c66","776d5b","6c674f","716654","615c51","93816a")
for prefix,palette,rough in (("pit",WALL,.839),("flag",FLAG,.359),("bed",BED,.801)):
    for i,shade in enumerate(palette):
        finishes[prefix+str(i)]=(shade,.011,rough+(i%3-1)*.042)

# Horizontal datums of the two cantilevered edge beams and the eaves.
A_BEAM=A-.534
A_RIM=A+.991
B_BEAM=A+2.286
B_FASCIA=B_BEAM+.207
B_RIM=B+.736
C_BEAM=C-.289
C_RIM=C+.877
FLUE_X=-5.74
FLUE_E=-4.535
HATCH_W=2.314
HATCH_E=5.845
HATCH_S=-5.512
HATCH_N=-3.49
MASTER_W=-5.345
MASTER_E=2.18
TRELLIS=6.064
GALLERY=-1.539
WEST=B+.356
# The sleeping terrace to the west is raised two risers.
BATH=STREAM+.767
BOWL=(14.769,-1.693,BATH)
RIDGE=11.064

finishes.update({
    "stalk":("43562d",0,.669),"anther":("deae37",0,.508),
    "wax-leaf0":("34522c",0,.546),"wax-leaf1":("627637",0,.501),
    "wax-leaf2":("7f9347",0,.564),"wax-leaf3":("3a612e",0,.424),
    "lavender":("bd669c",0,.679),"petal":("de92ac",0,.662),
    "porcelain":("fff7e9",.023,.403),"glaze":("654028",.073,.238),
    "patinated":("27312d",.468,.326),"cast-blue":("243037",.577,.279),
    "cast-high":("574b39",.639,.392),"cast-edge":("2e403d",.355,.467),
})
# Centres of the two trunk passages and the shear edge of the driveway.
TREES=((7.931,5.667),(12.004,3.526))
RIB_X=(3.126,4.081,5.038,6.027,7.071,8.021,8.984,9.943,10.87,11.864,12.807,13.833)
BROW=((3.313,10.901),(5.128,10.352),(8.284,10.164),(11.539,8.987),(13.71,8.532),(16.22,8.35))
finishes.update({
    "bridge-path":("b1a18b",.019,.765),"drive":("7e766b",.003,.923),
    "clay":("87694b",0,.801),"sand":("948672",0,.907),
})
WEST_BANK=-26.9
EAST_BANK=30.4
FIELD=-22.37
HILL=48.761
NORTH_BANK=((-28,-10.14),(-24,-8.849),(-20,-8.408),(-17,-7.385),
            (-14,-6.298),(-11.482,-5.935),(-8.927,-4.519),(-7.424,-3.638),
            (-6.267,-2.124),(-5.73,-1.997),(-2,-1.676),(5,-1.995),
            (13.126,-1.694),(15.981,-.819),(17.112,-.406),(18.753,-1.517),
            (23.69,-1.261),(26.911,-1.873),(29.225,-3.774),(30.9,-4.389))
SOUTH_BANK=((-28,-15.672),(-24.12,-14.486),(-20.214,-12.327),
            (-16.216,-9.771),(-14.73,-9.147),(-12.843,-10.04),(-10,-11.07),
            (-7.285,-11.946),(-3.011,-12.66),(-1.6,-13.42),(.93,-10.44),
            (3.495,-10.06),(5.132,-10.29),(8.768,-9.408),(14.517,-9.028),
            (18.534,-10.419),(22.859,-10.41),(26.452,-10.069),(30.779,-10.858))
FALL_LINE=((-13.75,1.01),(-11.9,.859),(-10.615,.434),(-10.068,-1.827),
           (-9.99,-2.954),(-9.853,-3.644),(-9.183,-4.201),
           (-8.032,-5.303),(-7.235,-5.558),(-6.655,-5.647),
           (-4.592,-5.873),(-2.147,-5.757),(-.46,-5.434),(4.66,-5.783))
TRACK_CUT=((-28,16.151),(-21.614,15.209),(-14.819,14.642),
           (-11.35,13.485),(-5.321,12.121),(-1.873,11.693),
           (1.14,11.241))+BROW+((17.614,7.685),(20.028,6.444),
           (23.953,4.982),(27.521,4.174),(30.591,1.644))
DRIVE_EDGE=((-27,10.813),(-17.908,10.021),(-11.242,9.144),
            (-8.735,8.746),(-4.815,8.622),(-3.71,7.332),(-1.65,6.165),
            (5.836,5.066),(6.963,5.05),(9.515,4.942),(10.813,3.097),
            (14.88,2.672),(15.725,1.006),(18.337,.21),(20.5,-.818),
            (25.1,-.93),(26.482,.33),(30.68,.663))
SHADES=("64543e","705e43","7d674a","6d5e43","6c5d46","6f6044","63553e","785f4b","75674d","7a674a")
CLIFF=("776e5e","6d695c","706b63","635e56","8b7f69","847f73","4e4a3e","63605a","827866","6d6c58")
MOSS=("475431","4e5a35","414d2e","525c30","3e4d2f","5a5c34","556138","59633a","4c5c37","596336")
for prefix,palette,m,r in (("rock",CLIFF,.04,.758),("loam",SHADES,.012,.948),("moss",MOSS,.008,.89)):
    for i,shade in enumerate(palette): finishes[prefix+str(i)]=(shade,m,r)
finishes.update({
    "cut-loam":("604936",.006,.829),"cut-coal":("433a31",.02,.752),
    "cut-sandstone":("8b735a",.016,.799),"cut-slate":("5f5a4b",.02,.753),
    "cut-root":("483526",0,.842),"grit":("5c5547",.03,.803),
    "waterline":("363b31",.066,.384),"wet-boulder":("393b33",.056,.285),
    "wet-shale":("4b493c",.088,.304),"wavelet":("5e6c61",.324,.239),
})
# Each run is a separate sheet, at a different speed across the fractured lip.
CHUTES=((-5.582,-5.729,1.076),(-5.81,-5.893,1.302),(-6.008,-6.053,.975),
        (-7.192,-7.409,1.427),(-7.457,-7.592,1.905),(-7.875,-7.938,1.325),
        (-8.235,-8.581,1.646),(-8.647,-8.774,1.599),(-9.061,-9.349,1.733),
        (-9.487,-9.734,1.104),(-9.821,-10.032,1.155),(-10.086,-10.247,1.473))
# North link. The WPC physical mobility diagram counts 37 upward
# steps under the walk. Plan 3 resolves the lower radial flight. Individual
# rises and the spacing of the upper groups are interpolated.
KNEE=(2.978,13.932)
ELBOW=(-1.244,22.259)
TURN_RADIUS=6.684
WALK_IN=5.486
WALK_OUT=7.881
WALK_T=(0,.265,.914,1.552,2.241,2.586)
GUEST_LID=GUEST+88*INCH+.168
GARAGE_2=GUEST+92.625*INCH
GARAGE_ROOF=GARAGE_2+2.46
# Inside of the spring-fed pool. Set out in feet and inches like the house.
SPRING_X=17.811
SPRING_Y=26.153
SPRING_W=30*FT+INCH
SPRING_D=13*FT
SPRING_LIP=GUEST+27.75*INCH
SPRING_WATER=SPRING_LIP-.134
SPRING_FLOOR=SPRING_WATER-6*FT
# Assembly helpers

def pitkey(r):
    return "pit"+str(int(sample(r,0,len(WALL))))

def chipped(s,shade,r,p,q,z1,z2,depth,project,silt):
    # Local tangent and inward normal. Cleft faces have a broken lower
    # arris and a shallow return into the shadow joint behind the face.
    x,y=p
    dx,dy=q[0]-x,q[1]-y
    span=hypot(dx,dy)
    if span<.014 or z2-z1<.009: return
    tx,ty=dx/span,dy/span
    sl=sample(r,-.009,.009)
    cham=min(sample(r,.005,.019),span*.16,(z2-z1)*.245)
    count=max(2,min(7,int(span/.167)+1))
    stop=sample(r,.002,.004)
    offsets=[stop]+[span*(i+sample(r,-.31,.31))/count for i in range(1,count)]+[span-stop]
    projection=[project+sample(r,-.015,.015) for u in offsets]
    levels=[sl*(f/span-.5) for f in offsets]
    def pt(t,u,z):
        return (x+tx*t+ty*u,y+ty*t-tx*u,z)
    lo=z1+sample(r,.001,.004)
    hi=z2-sample(r,.001,.004)
    middle=[]
    for z,inset in ((lo,1),(lo+cham,0),(hi-cham,0),(hi,1)):
        row=[]
        for i,(t,d) in enumerate(zip(offsets,projection)):
            k=(1 if not i else -1 if i==count else 0)
            u=t+k*inset*cham+sample(r,0,.005)*k
            row.append(pt(u,d-inset*cham+sample(r,-.009,.009),z+levels[i]+sample(r,-.003,.003)))
        row.extend((pt(span-stop,-depth,z),pt(stop,-depth,z)))
        middle.append(row)
    loft(s,shade,middle,smooth=False,caps=True)
    if silt and sample(r)<.17:
        j=int(sample(r,0,count))
        row=middle[1]
        a,b=row[j],row[j+1]
        z=sample(r,lo+cham,hi-cham)
        p1=(a[0]+ty*.004,a[1]-tx*.004,z)
        p2=(b[0]+ty*.004,b[1]-tx*.004,z+sl)
        mid=((a[0]+b[0])*.5+ty*.011,(a[1]+b[1])*.5-tx*.011,z-.008)
        solid(s,"cleft",(p1,mid,p2))

def ledgestone(s,x0,y0,x1,y1,z0,z1,seed,sides="senw",weight=1.,damp=False):
    """Random ashlar. Stones in neighbouring walls share course levels.
    The named front side faces south. Vary the bonding and quoin direction
    by course, with occasional thinner split courses and projecting ledges.
    """
    if min(x1-x0,y1-y0,z1-z0)<=0: raise ValueError("stone boundaries")
    r=[seed+881]
    w=min(.084,(x1-x0)*.19,(y1-y0)*.19)
    rect(s,"deep" if damp else "mortar",x0+w*.7,y0+w*.7,z0+.003,x1-w*.7,y1-w*.7,z1-.003)
    corners=((x0,y0),(x1,y0),(x1,y1),(x0,y1))
    z=z0
    course=0
    while z<z1-.014:
        u=sample(r)
        h=weight*(sample(r,.038,.075) if u<.27 else sample(r,.076,.137) if u<.81 else sample(r,.14,.242))
        if z+h>z1-.045: h=z1-z
        band=sample(r,-.008,.017)+(.046 if u<.15 else 0)
        for i,(x,y) in enumerate(corners):
            if "senw"[i] not in sides: continue
            x2,y2=corners[(i+1)%4]
            length=hypot(x2-x,y2-y)
            dx=(x2-x)/length
            dy=(y2-y)/length
            cap=w*.72 if (i+course)%2 else -band-.004
            t=cap
            while t<length-cap-.01:
                span=sample(r,.255,1.106)*weight
                if t+span>length-cap-.208: span=length-cap-t
                n=2 if h>.121 and sample(r)<.239 else 1
                f=z+h*sample(r,.342,.67)
                for j in range(n):
                    lo=f if j else z
                    hi=f if n>1 and not j else z+h
                    shade=pitkey(r)
                    if damp and sample(r)<min(.83,.86+.39*(STREAM-z)):
                        shade="bed"+str(int(sample(r,0,len(BED))))
                    d=band+sample(r,-.019,.026)
                    if (not j and h<.1 and sample(r)<.12): d+=sample(r,.035,.087)
                    p=(x+t*dx,y+t*dy)
                    q=(x+(t+span)*dx,y+(t+span)*dy)
                    chipped(s,shade,r,p,q,lo,hi,w+.008,d,True)
                t+=span
        z+=h
        course+=1

def wallpack(s,rects,z0,z1,seed=41,weight=1.,damp=False):
    for i,plan in enumerate(rects):
        x,y,u,v=plan[:4]
        sides=plan[4] if len(plan)>4 else "senw"
        ledgestone(s,x,y,u,v,z0,z1,seed+i*157,sides,weight,damp)

def clipped(poly,dx,dy,limit):
    # Keep the half plane dx*x + dy*y <= limit.
    if not poly: return []
    inside=[]
    last=poly[-1]
    a=dx*last[0]+dy*last[1]-limit
    for p in poly:
        b=dx*p[0]+dy*p[1]-limit
        if (a>0)!=(b>0):
            t=a/(a-b)
            inside.append((last[0]+t*(p[0]-last[0]),last[1]+t*(p[1]-last[1])))
        if b<=0: inside.append(p)
        last=p
        a=b
    return inside

def flagshape(s,poly,r,top,t=.0508,gap=.004,palette="flag",factor=1.):
    n=len(poly)
    if n<3: return
    cx=sum(x for x,y in poly)/n
    cy=sum(y for x,y in poly)/n
    m=max(.012,sum(hypot(x-cx,y-cy) for x,y in poly)/n)
    shade=palette+str(int(sample(r,0,10)))
    u=sample(r,-.001,.001)*factor
    v=sample(r,-.001,.001)*factor
    dz=sample(r,-.0016,.0016)*factor
    ps=[]
    for i,(x,y) in enumerate(poly):
        x2,y2=poly[(i+1)%n]
        x1,y1=poly[i-1]
        e=hypot(x2-x,y2-y)
        if e<.001: continue
        f=hypot(x1-x,y1-y)
        a=min(e*.21,f*.21,sample(r,.006,.038)*factor)
        if a>.006:
            ps.append((x+a*(x1-x)/f,y+a*(y1-y)/f))
        ps.append((x+a*(x2-x)/e,y+a*(y2-y)/e))
        if e>.154:
            k=sample(r,.32,.68)
            p=sample(r,-.001,.005)*factor
            ps.append((x+k*(x2-x)+p*(y-y2)/e,y+k*(y2-y)+p*(x2-x)/e))
    if len(ps)<3: return
    rows=[]
    for z,g in ((top-t,gap),(top-.004,gap),(top,gap+.003)):
        a=max(.25,1-g/m)
        rows.append([(cx+(x-cx)*a,cy+(y-cy)*a,z+dz+u*(x-cx)+v*(y-cy)) for x,y in ps])
    loft(s,shade,rows,smooth=False,caps=True)

def paving(s,x0,y0,x1,y1,z,seed,interval=.604,rough=1.,material="flag",bed=True):
    """Irregular flags, cut to the walls and continuous across a sash line.
    The finished floor is the datum. Stair openings are left between fields.
    """
    r=[1791+seed]
    w=x1-x0
    d=y1-y0
    if w<=.025 or d<=.025: raise ValueError("paving limits")
    if bed: rect(s,"joint",x0,y0,z-.059,x1,y1,z-.009*max(rough,1))
    m=max(1,round(w/interval))
    n=max(1,round(d/interval*1.12))
    grid={(i,j):(x0+(i+sample(r,.112,.888))*w/m,y0+(j+sample(r,.124,.876))*d/n)
          for j in range(n) for i in range(m)}
    for (i,j),(x,y) in grid.items():
        poly=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
        for u in range(max(0,i-3),min(m,i+4)):
            for v in range(max(0,j-3),min(n,j+4)):
                if u==i and v==j: continue
                q,p=grid[(u,v)]
                dx=q-x
                dy=p-y
                poly=clipped(poly,dx,dy,(dx*(q+x)+dy*(p+y))*.5)
        if sample(r)<.25 and len(poly)>4:
            a=sample(r,0,pi)
            dx,dy=cos(a),sin(a)
            cut=x*dx+y*dy+sample(r,-.05,.05)
            for k in (-1,1):
                flagshape(s,clipped(poly,k*dx,k*dy,k*cut),r,z,palette=material,factor=rough)
        else:
            flagshape(s,poly,r,z,palette=material,factor=rough)

def pavepack(s,areas,z,seed=421,interval=.604,rough=1.,material="flag"):
    for i,(x,y,u,v) in enumerate(areas):
        paving(s,x,y,u,v,z,seed+i*617,interval,rough,material)

def slab(s,key,x,y,u,v,lo,hi,b=.018,corner=.028):
    # Soft sanded edges, flat faces. Generate tangent normals around bends.
    if u<=x or v<=y or hi<=lo: raise ValueError("slab boundaries")
    r=min((u-x)*.46,(v-y)*.46,corner)
    b=min(b,r*.96,(hi-lo)*.47)
    corners=[(u-r,v-r),(x+r,v-r),(x+r,y+r),(u-r,y+r)]
    def loop(t,z):
        row=[]
        for j,(a,d) in enumerate(corners):
            for angle in circle(j*pi/2,(j+1)*pi/2,6):
                row.append((a+t*cos(angle),d+t*sin(angle),z))
        return row
    path=[loop(r-b+b*cos(t),lo+b+b*sin(t)) for t in circle(-pi/2,0,4)]
    path.extend(loop(r-b+b*cos(t),hi-b+b*sin(t)) for t in circle(0,pi/2,4))
    solid(s,key,path[0][::-1])
    loft(s,key,path)
    solid(s,key,path[-1])

def roll(s,x,y,u,v,z,r=.096,shade="wax"):
    rod(s,shade,(x,y,z),(u,v,z),r,32)
    for a,b in ((x,y),(u,v)): oval(s,shade,(a,b,z),(r,r,r),28,14)

def shadeband(s,area,level,t=.217,edges="senw"):
    x,y,u,v=area
    r=t*.49
    c=level-t/2
    slab(s,"tray",x,y,u,v,level-t,level,.032,.044)
    for a,b,k in (((x,y),(u,y),"s"),((u,y),(u,v),"e"),((u,v),(x,v),"n"),((x,v),(x,y),"w")):
        if k not in edges: continue
        roll(s,*a,*b,c,r)
        dx=b[0]-a[0]
        dy=b[1]-a[1]
        n=max(1,int(hypot(dx,dy)/1.356))
        for f in range(n):
            q=(f+.5)/n
            px=a[0]+dx*q-.095*dy/hypot(dx,dy)
            py=a[1]+dy*q+.095*dx/hypot(dx,dy)
            drum(s,"tarnish",.032,level-t-.01,level-t+.003,20,(px,py,0),.0017)
            drum(s,"recess",.023,level-t-.011,level-t-.009,20,(px,py,0))

def sill(s,x,y,u,v,bottom,crest,wet=False):
    # The top and under edge are rounded. Keep the thin horizontal
    # highlight on the inside of a parapet as distinct from the rolled eave.
    slab(s,"wet-wall" if wet else "tray",x,y,u,v,bottom,crest,.044,.062)
    if u-x>v-y:
        rect(s,"rack",x+.053,y+.059,bottom-.003,u-.053,y+.068,bottom+.003)
    else:
        rect(s,"rack",x+.059,y+.053,bottom-.003,x+.068,v-.053,bottom+.003)

def bedface(s,areas,level,thickness,shade="overhang"):
    for n,(x,y,u,v) in enumerate(areas):
        rect(s,shade,x,y,level-thickness,u,v,level-.051)

def terrace(s,areas,lo,crest):
    for i,(x,y,u,v) in enumerate(areas):
        sill(s,x,y,u,v,lo+.0012*(i%3),crest-.0009*(i%4))

def steel_window(s,line,z0,z1,lights,rails=(),openings=(),thin=False,glass="creek-glass",blind=False):
    """Faces right when traversing line. Each light can be a door or opening
    casement. Handles and the back strap lie on the occupied side. Keep
    the exposed steel web, bead and lower water bar distinct from the glass.
    """
    x0,y0,x1,y1=line
    span=hypot(x1-x0,y1-y0)
    dx,dy=(x1-x0)/span,(y1-y0)/span
    angle=atan2(dy,dx)
    def pt(u,v,z):
        return (x0+dx*u-dy*v,y0+dy*u+dx*v,z)
    def bar(sh,a,b,lo,hi,off,dp,bvl=0):
        if b>a and hi>lo:
            box(s,sh,pt((a+b)/2,off,(lo+hi)/2),(b-a,dp,hi-lo),angle,bvl)
    bars=[0]+([span*i/lights for i in range(1,lights)] if isinstance(lights,int) else list(lights))+[span]
    levels=[z0]+[z0+z for z in rails if z0+.087<z+z0<z1-.087]+[z1]
    window=.036 if thin else .052
    for i,q in enumerate(bars):
        edge=window*.54 if i==0 or i==len(bars)-1 else window*.41
        bar("red",q-edge,q+edge,z0,z1,0,.074,.0024)
        bar("edge",q-edge*1.29,q+edge*1.29,z0,z1,-.038,.012)
        bar("rust",q-edge*.35,q+edge*.35,z0+.006,z1-.006,.046,.032)
    for i,z in enumerate(levels):
        h=window if i==0 or i==len(levels)-1 else window*.72
        bar("red",-.004,span+.004,z-h*.5,z+h*.5,0,.067,.0027)
        bar("edge",-.007,span+.007,z-h*.5,z-h*.33,-.04,.027)
    bar("rust",-.007,span+.007,z0-.031,z0-.018,-.008,.154,.002)
    bar("edge",-.006,span+.006,z0-.038,z0-.016,-.081,.011)
    for i,(a,b) in enumerate(zip(bars,bars[1:])):
        if b-a<.082: raise ValueError("steel pitch")
        pivot=1 if i%2==0 else -1
        striker=b-.065 if pivot>0 else a+.065
        hinge=a+.034 if pivot>0 else b-.034
        moving=i in openings
        for j,(lo,hi) in enumerate(zip(levels,levels[1:])):
            k=.04 if moving else .023
            for q in (a+k,b-k):
                bar("rust" if moving else "putty",q-.006,q+.006,lo+.009,hi-.009,-.004,.028)
            for z in (lo+k*.719,hi-k*.719):
                bar("rust" if moving else "putty",a+.014,b-.014,z-.006,z+.006,-.006,.026)
            if moving:
                for q in (a+k-.008,b-k+.008):
                    bar("edge",q-.012,q+.012,lo+.012,hi-.013,-.013,.048,.0019)
                for z in (lo+.029,hi-.029):
                    bar("red",a+.013,b-.013,z-.01,z+.01,-.014,.048,.0021)
            # One two-sided sheet rather than double opacity from a solid pane.
            solid(s,glass,[pt(u,.004,z) for u,z in ((a+k*.77,lo+.012),(b-k*.77,lo+.012),(b-k*.77,hi-.012),(a+k*.77,hi-.012))])
        if moving:
            latch=z0+min(1.029,(z1-z0)*.518)
            bar("rust",striker-.023,striker+.023,latch-.098,latch+.099,.059,.022,.003)
            for z in (latch-.073,latch+.073):
                rod(s,"copper",pt(striker,.065,z),pt(striker,.072,z),.006,8)
            pipe(s,"copper",[pt(striker,.056,latch),pt(striker,.111,latch),pt(striker-pivot*.029,.123,latch-.009),pt(striker-pivot*.129,.117,latch-.026)],.009,10)
            for z in (z0+.128,z1-.144):
                p=pt(hinge,-.049,z)
                drum(s,"edge",.012,-.061,.061,12,p,.002)
                drum(s,"tarnish",.0129,-.006,.006,12,p)
        if blind:
            v=sample([9301+i*599],.07,.31)
            bar("linen",a+.023,b-.023,z1-v,z1-.047,.12,.013)
            rod(s,"walnut",pt(a+.021,.126,z1-v),pt(b-.021,.126,z1-v),.009,10)

def riseglass(s,x,y,u,v,z,w,bays,step=.348):
    n=max(1,round((w-z)/step))
    steel_window(s,(x,y,u,v),z,w,bays,[(w-z)*j/n for j in range(1,n)],(),True)

def leaf_shield(s,x,y,z,w,angle=0):
    def pt(u,v,h): return (x+w*(u*cos(angle)-v*sin(angle)),y+w*(v*cos(angle)+u*sin(angle)),z+w*h)
    outline=[(-.94,.814),(-.783,-.267),(.012,-.967),(.787,-.267),(.94,.814)]
    sides=[[pt(u*k,v,h*k) for u,h in outline] for v,k in ((-.122,1),(-.03,1),(.061,.9))]
    loft(s,"rust",sides,smooth=False,caps=True)
    solid(s,"zinc",[pt(u*.896,-.129,h*.894) for u,h in outline])
    rod(s,"led",pt(0,-.136,-.253),pt(0,-.167,-.253),w*.291,16)

def branch_leaf(s,p,ang,roll,w,d,colour,pitch=.12):
    x,y,z=p
    co,si=cos(ang),sin(ang)
    def point(t,f,q):
        b=f*w
        return (x+d*t*co-b*si,y+d*t*si+b*co,z+d*(pitch*t+q)+b*roll)
    tip=point(1,0,.018)
    vein=point(.468,0,.091)
    for side in (-1,1):
        a=point(.224,side*.68,.025)
        b=point(.563,side,.058)
        c=point(.787,side*.59,.037)
        solid(s,colour,[p,a,vein][::-side])
        solid(s,colour,[a,b,c,vein][::-side])
        solid(s,colour,[c,tip,vein][::-side])

def flowers(s,x,y,z,r,col="cream",k=1,petals=5):
    n=petals
    az=sample(r,0,tau)
    tilt=sample(r,.103,1.276)
    a=Vector((cos(az)*sin(tilt),sin(az)*sin(tilt),cos(tilt)))
    u=Vector((-sin(az),cos(az),0))
    v=a.cross(u)
    p=Vector((x,y,z))
    for i in range(n):
        t=i*tau/n+.273
        l=k*sample(r,.019,.032)
        along=(cos(t)*u+sin(t)*v)*l
        across=(-sin(t)*u+cos(t)*v)*l
        verts=[tuple(p+along*b+across*c+a*l*q) for b,c,q in
               ((.076,-.047,0),(.67,-.53,.133),(.982,-.39,.344),(1.02,.012,.398),
                (.956,.442,.332),(.68,.533,.198),(.094,.108,.016))]
        solid(s,col,verts)
    rod(s,"anther",p,p+a*.009*k,.0064*k,7)

def spill(s,r,x,y,z,blossoms=True,petal="porcelain",radius=.191,n=12):
    for i in range(n):
        a=sample(r,0,tau)
        L=sample(r,.38,1.09)*radius
        h=sample(r,-.55,.937) if not blossoms else sample(r,.13,.985)
        p=(x,y,z)
        q=(x+cos(a)*L,y+sin(a)*L,z+radius*h)
        stem=[p,(p[0]+cos(a)*L*.37,p[1]+sin(a)*L*.37,z+radius*.45),q]
        taper(s,"stalk",stem,.0032,.0019,5)
        for j in range(4):
            t=sample(r,.23,.84)
            base=tuple(stem[1][b]*(1-t)+q[b]*t for b in range(3))
            branch_leaf(s,base,a+(-1)**j*sample(r,.523,2.41),sample(r,-.4,.4),
                        radius*sample(r,.088,.166),radius*sample(r,.226,.482),
                        "wax-leaf"+str(int(sample(r,0,4))),sample(r,-.651,.681))
        if blossoms: flowers(s,*q,r,petal,sample(r,.701,1.035))

def bent_edge(s,points,z,h,w=.22,shade="tray"):
    """A cast parapet with a continuous fillet along an open angled path.
    Circular turns keep the close-range highlight unbroken at the corners.
    """
    path=[]
    half=w/2
    for j,(x,y) in enumerate(points):
        prev=points[max(0,j-1)]
        nxt=points[min(j+1,len(points)-1)]
        a=atan2(y-prev[1],x-prev[0])
        b=atan2(nxt[1]-y,nxt[0]-x)
        if not j:
            path.append((x,y,b))
        elif j==len(points)-1:
            path.append((x,y,a))
        else:
            delta=(b-a+pi)%tau-pi
            side=1 if delta>0 else -1
            r=half+.031
            p=x-r*cos(a)-side*r*sin(a)
            q=y-r*sin(a)+side*r*cos(a)
            for t in circle(a,a+delta,11):
                path.append((p+side*r*sin(t),q-side*r*cos(t),t))
    profile=[]
    for u,v,t in ((half-.036,z+.036,-pi/2),(half-.036,h-.036,0),
                  (.036-half,h-.036,pi/2),(.036-half,z+.036,pi)):
        for phi in circle(t,t+pi/2,6):
            profile.append((u+.036*cos(phi),v+.036*sin(phi)))
    sides=[[(x-u*sin(t),y+u*cos(t),v) for u,v in profile] for x,y,t in path]
    loft(s,shade,sides,smooth=True)
    solid(s,shade,sides[0][::-1])
    solid(s,shade,sides[-1])

def clay_form(s,key,levels,n=40,seed=.3):
    """Lost-wax volumes. Levels are (x, y, z, rx, ry), with a small
    asymmetric tool ripple fading into the tips. Local front is -Y.
    """
    rows=[]
    for x,y,z,u,v in curve(levels,3):
        if u<=.0001 or v<=.0001:
            rows.append([(x,y,z)])
            continue
        row=[]
        for i in range(n):
            a=tau*i/n
            t=1+.029*sin(a*4+z*12+seed)+.013*cos(a*9-z*25)+.008*sin(z*119-a*7+seed)
            row.append((x+u*t*sin(a),y-v*t*cos(a),z+.0019*sin(a*11+z*15)))
        rows.append(row)
    loft(s,key,rows,smooth=True)

def through(u,profile):
    if u<=profile[0][0]: return profile[0][1]
    for (a,b),(x,y) in zip(profile,profile[1:]):
        if u<=x: return b+(y-b)*(u-a)/(x-a)
    return profile[-1][1]

def sat(t):
    return min(1.,max(0.,t))

def scurve(t):
    f=sat(t)
    return f*f*(3-2*f)

def mix(a,b,t):
    return a+(b-a)*t

def swell(x,y,scale=1.):
    x,y=x*scale,y*scale
    return (.57*sin(x*1.16+sin(y*1.41))+.36*cos(y*1.16-x*.831)
            +.17*sin(x*1.79+.283*y)*cos(y*2.576-x)-.16*sin(4.424*y-.86*x))

def northbank(x):
    return through(x,NORTH_BANK)+.244*swell(x,1.23,.773)

def southbank(x):
    return through(x,SOUTH_BANK)+.308*swell(x,1.73,.978)

def rim_x(y):
    return through(y,FALL_LINE)+.051*sin(4.79*y)-.037*cos(7.313*y)

def back_cut(x):
    return through(x,TRACK_CUT)+.21*swell(x,4,.949)+.103*swell(x,3,2.8)

def terrace_grade(x,y):
    # A rise of about 42 feet between the stream and guest pavilion.
    ridge=back_cut(x)
    high=GUEST-4.497
    detail=.166*swell(x,y,1.543)+.066*swell(x,y,4.257)
    offset=y-ridge
    a=high-.514+.193*swell(x,y,.645)+detail
    b=GUEST-.172+max(0,y-33.864)*.281
    b=mix(b,GUEST-.14,scurve((y-24.51)/.66)*scurve((45.64-y)/2.24)*scurve((26.263-x)/6.678)*scurve((x+23.184)/10.234))
    base=mix(a,b,scurve((y-14.088)/12.346))
    # Above the drive a rough slope rises into the guest court, cut for
    # the carport and the near bank of the spring pool.
    vault=scurve((y-23.112)/5)*scurve((x+29.9)/2.827)*scurve((28.51-x)/2.146)
    if x<-8.994:
        bound=48.488+.5773*(x+4.456)
        cap=1-scurve((y-bound-.21)/.917)
        pad=GUEST-.047+(x+9.67)*.006+.054*swell(x,y,.58)+.013*swell(x,y,3.72)
        base=mix(base,pad,vault*cap)
        base+=scurve((y-bound-.21)/.966)*1.389*scurve((-x-8.997)/2.315)
    if x>-10.095 and x<17.077:
        if y>25.129: base=mix(base,GUEST-.168,scurve((y-25.129)/1.33))
        base+=scurve((y-42.9)/3.526)*1.95*scurve((17.063-x)/1.313)*scurve((x+10.086)/1.422)
        if x< -1.496 and y>31.09: base=min(base,GUEST-.171+.29*max(0,y-48.362))
    if 4.173<x<16.746:
        base-=.244*scurve((x-4.173)/1.017)*scurve((16.746-x)/1.893)*scurve((27.402-y)/.513)*scurve((y-23.604)/1.401)
    if x>16.865:
        pool=max(abs(x-22.163)-4.992,abs(y-28.305)-2.125)
        if pool<.782: base=mix(GUEST-1.935,base,scurve((pool+.02)/.742))
        if y>29.952 and x<26.996: base=mix(base,min(base,GUEST-.143),scurve((42.775-y)/6.132)*scurve((26.995-x)/1.334))
        if x>=26.996: base-=scurve((x-26.996)/3.321)*2.444
        if 25.124<x<29.432 and 30.318<y<34.237:
            b=GUEST-.207-.359*max(0,x-25.73)
            base=mix(base,min(base,b),scurve((y-30.318)/.32)*scurve((34.237-y)/.557)*scurve((29.432-x)/1.277))
    # Keep the slope below the curved walk on its inside and outside.
    radius=hypot(x-ELBOW[0],y-ELBOW[1])
    if x<.297 and abs(radius-TURN_RADIUS)<3.842:
        t=max(0,min(1,(atan2(ELBOW[0]-x,ELBOW[1]-y))/2.636))
        low=C-.573+4.478*t-.488*scurve((t-.601)*6)*scurve((1.05-t)*7)
        excess=abs(radius-TURN_RADIUS)-(1.9 if radius<TURN_RADIUS else 1.007)
        base=min(base,low+scurve(excess/1.946)*3.794)
    if -3.39<x<7.715 and 9.605<y<18.314:
        base=min(base,C-.698+.052*(y-12))
        delta=hypot(x-KNEE[0],y-KNEE[1])
        if x>-.506 and y<17.565:
            flank=scurve((delta-3.181)/1.602)*scurve((x-3.477)/1.521)
            low=B-.519+.162*max(0,y-13.657)
            cap=low+flank*3.16+scurve((y-16.113)/1.417)*2.302
            base=mix(base,min(base,cap),scurve((x+.412)/1.176))
    if -6.749<x<.315 and 26.287<y<30.211: base=min(base,GUEST-.61)
    if y>42.193 and x> -1.574:
        base=mix(base,GUEST+.044+.359*(y-42.192)+.429*swell(x,y,.478),scurve((y-42.193)/4.596))
    return base

def ground(x,y):
    # Heights refer to the rock bed. Water, leaf litter, road material
    # and the broken nose of the falls each have separate geometry.
    ledge=rim_x(y)
    dn=y-northbank(x)
    ds=southbank(x)-y
    n=swell(x,y,.841)
    e=swell(x,y,2.886)
    little=.059*n+.034*e
    top=STREAM-.34+little+.186*scurve((7.923-x)/11.441)
    if x>14.12:
        top-=.081*scurve((x-14.)/13)
    pond=POND-.316+.194*scurve((-x-7.11)/19.744)+.049*n+.018*e
    bottom=mix(pond,top,scurve((x-ledge-1.363)/1.033))
    if ds>-.439:
        # The trail on the right bank is above the photographed rock lip.
        h=9.999+min(2.862,max(0,ds-2.119)*.128)
        near=min(1,scurve((x+17.843)/19.219))
        width=9.47-7.314*scurve((x+5.688)/23.328)
        crown=pond+1.02+.145*(ds+2.53)+.71*n
        upland=mix(crown,h+.279*n+.086*e,near)
        if x>18.079:
            approach=scurve((x-17.421)/2.825)*scurve((27.751-x)/1.834)
            path=A-.044+max(0,-y-11.414)*.039+.016*n
            upland=mix(upland,path,approach)
        bottom=mix(bottom,upland,scurve((ds+.437)/width))
        if 18.591<x<26.883: bottom=mix(bottom,A-.049+.015*n,scurve((-y-10.238)/1.234)*scurve((y+13.771)/.934))
    if dn>-.407:
        edge=through(x,DRIVE_EDGE)
        retreat=back_cut(x)
        slope=.297*n+.099*e
        if x<-6.172:
            h=mix(pond+.026,STREAM-.17,scurve((dn-.261)/5.825))
            h=mix(h,A-.485,scurve((dn-3.166)/8.716))
            h+=slope
        else:
            h=min(A-.52,STREAM+.338+.258*dn)+slope
            if 6.718<x<15.432 and y<2.198: h=min(h,STREAM-.279+little)
        near=mix(bottom,h,scurve((dn+.403)/1.997))
        # Sloping rock upon which the west terrace lands.
        hump=max(0,1-((x+16.441)/3.72)**2-((y-8.704)/3.043)**2)
        bed=near+hump*(3.358+.397*e)
        approach=scurve((y-edge+1.031)/1.009)
        z=A-.019+.019*n+.009*e
        if x<-10: z+=(-x-10)*.045
        bed=mix(bed,z,approach)
        if x>15.107 and y>-.922:
            bed=mix(bed,z,scurve((x-15.168)/.893)*scurve((y+.922)/1.003))
        if x>18.536: bed=mix(bed,z,scurve((y+1.236)/.568))
        # Do not build up under the water stair, pool or loggia.
        if -5.771<x<6.214 and y<5.753:
            bed=min(bed,A-.594)
        if 6.11<x<15.34 and y<2.19: bed=min(bed,STREAM-.42+little)
        if 15.453<x<18.917 and y>-.39: bed=min(bed,A+.065+(y+.39)*.665)
        if y>6.551 and x<5.799: bed=max(bed,A-.14)
        if y>retreat-.17:
            cap=terrace_grade(x,y)
            bed=mix(bed,cap,scurve((y-retreat+.17)/1.051))
        if -20.793<x<-16.914 and 4.369<y<12.184:
            snout=scurve((x+20.793)/1.012)*scurve((-16.914-x)/.806)
            bed=mix(bed,min(bed,A+.262+.043*n+.163*(y-9.8)),snout)
        bottom=bed
    return max(.097,bottom)

def grade_colour(x,y,z):
    if y<=northbank(x) and y>=southbank(x):
        if x<rim_x(y)+1.992: return "wet-shale" if x<rim_x(y) else "deep"
        return "bed"+str((4,1,5,1,7,7,8,5,7,6)[int(4.97+4.43*sin(x*4.82-y*7.8))])
    if y>through(x,DRIVE_EDGE)-.021 and y<back_cut(x) and abs(z-A)<1.643:
        return "drive"
    if x>19.495 and x<26.444 and y<-10.229: return "drive"
    if x<-9.49 and y>30.151 and y<48.484+.5773*(x+4.456): return "drive"
    k=(4.7+3.427*swell(x,y,.716)+1.379*sin(x*4.514+y*4.394))
    i=int(min(9,max(0,k)))
    if y>22 or (z>1 and swell(x,y,.77)+.547*swell(x,y,.426)>-.214):
        return "moss"+str(i)
    return "loam"+str(i)

def shale(s,r,cx,cy,z,rx,ry,height,angle=0,tilt=.03,cross=.04,
          damp=False,green=.16,flat=.32,shapes=1.,n=14):
    """An angular, bedded slab with explicit planes of cleavage.
    The top is at z. The partial windward bevel and two separate bedding
    ribs vary along the split face. No image data is used for the rock.
    """
    c,d=cos(angle),sin(angle)
    key=int(sample(r,0,10))
    def tint(j,k=0):
        if damp and (j<2 or sample(r)<.19):
            return "wet-boulder" if key%3==1 else "wet-shale"
        if j>=6 and sample(r)<green: return "moss"+str((key+j+k)%9)
        return "rock"+str((key+k)%10)
    crevice=sample(r,.21,.66)
    px,py=sample(r,-.141,.14)*rx,sample(r,-.098,.12)*ry
    power=sample(r,.398,.797)
    def sp(x): return (-1 if x<0 else 1)*abs(x)**power
    dis=sample(r,-.367,.344)
    outline=[]
    for i in range(n):
        a=(i+sample(r,-.253,.273))*tau/n
        radius=sample(r,.899,1.097)
        x=radius*sp(cos(a))
        y=radius*sp(sin(a))
        x+=dis*y*.52
        outline.append((x*rx,y*ry,sample(r,-.096,.075),sample(r,-.081,.086)))
    rows=[]
    shape=[(.73,.0),(.929,.055),(1,crevice-.089),(.976,crevice-.039),(.887,crevice),
           (.995,crevice+.034),(1.035,.81),(.931,.921),(.77,.973),(.361,1)]
    for j,(weight,t) in enumerate(shape):
        row=[]
        for x,y,b,u in outline:
            a=weight*(1+sample(r,-.046,.038)+u*t)
            k=x*a+px*(t-.5)
            l=y*a+py*(t-.5)
            v=t+b*(.389 if j>=7 else .642)+sample(r,-.022,.022)
            if j==9: v=1+b*flat
            zz=z+(v-1)*height+tilt*k+cross*l
            row.append((cx+c*k-d*l,cy+d*k+c*l,zz))
        rows.append(row)
    rows.append([(cx+px*.582,cy+py*.45,z)])
    offset=len(s["v"])
    for row in rows: s["v"].extend(row)
    face(s,tint(0),list(range(offset,offset+n))[::-1])
    for j in range(len(rows)-1):
        u=offset+j*n
        for i in range(n):
            a,b=u+i,u+(i+1)%n
            k=sample(r)
            tone=tint(j,0 if k<.866 else (i//3)%2+1)
            if j==3: tone="grit" if not damp else "waterline"
            if j==len(rows)-2: face(s,tone,[a,b,u+n],True)
            elif k>.41:
                face(s,tone,[a,b,a+n],j>6)
                face(s,tone,[a+n,b,b+n],j>6)
            else:
                face(s,tone,[a,b,b+n],j>6)
                face(s,tone,[a,b+n,a+n],j>6)
    # Local lenses along open bedding cracks, interrupted at fractures.
    for i in range(n):
        if sample(r)>.376*shapes: continue
        p=rows[5][i]
        q=rows[5][(i+1)%n]
        dx,dy=q[0]-p[0],q[1]-p[1]
        k=sample(r,.203,.622)
        m=min(.086,min(rx,ry)*.114)
        zc=p[2]+(q[2]-p[2])*k
        end=sample(r,.59,.996)
        h=sample(r,.017,.048)*height
        points=[(p[0],p[1],p[2]),(p[0]+k*dx+m*dy,p[1]+k*dy-m*dx,zc-h),
                (p[0]+dx*end,p[1]+dy*end,q[2])]
        solid(s,"waterline" if damp else "grit",points[::-1])
        solid(s,"moss4" if green>.63 else tone,[points[0],(p[0]+k*dx,p[1]+k*dy,zc+h),points[1]])

def schist(s,r,x,y,h,w,d,t,tilt=0,faceangle=.0):
    # Step back successive broken blocks on a shared bedding plane.
    bend=sample(r,-.133,.152)
    n=max(2,int(t/.53))
    for i in range(n):
        a=i/n
        b=(i+1)/n
        shale(s,r,x+.177*a,y+.096*i,h+t*b,w*sample(r,.77,1.09),
              d*sample(r,.828,1.124),t*(b-a)+.154,faceangle+bend,tilt,.108,
              h+t*b<1.826,.18+.43*a,.25,1.,14)

def surface(x,y,lower=False):
    wave=.006*swell(x,y,7.431)+.004*swell(x,y,3.201)
    if lower:
        # Wind ripples are elongated when the bed flattens. Just below
        # the lip the splashes contribute larger circular waves.
        v=0
        for cy in (-4.978,-6.451,-7.697,-8.856):
            d=hypot(x-rim_x(cy)+1.268,y-cy)
            v+=.061*cos(15.552*d+.33*x)*exp(-.862*d)
        return POND+.0087*sin(9.924*x+2.451*y+swell(x,y,2.69))+1.61*wave+v
    d=max(0,x-rim_x(y))
    return STREAM+wave+.033*scurve(x/31.6)+.013*swell(x,y,.576)-.048*exp(-3.418*d)

def drop_edge(y):
    # The west fork crosses the sloping slab instead of starting inside it.
    return rim_x(y)-2.656*scurve((y+6.372)/.721)

def flow_point(y,speed,t,phase=0.,drift=0.):
    # An instantaneous ballistic sheet, with acceleration in metres/sec².
    # On the diagonal the initial velocity follows the local outward normal.
    x=drop_edge(y)
    slope=(rim_x(y+.229)-rim_x(y-.229))/.458
    slip=max(-.932,min(-.523,slope*.283-.642))
    vy=slip*speed+drift
    vx=speed*sqrt(max(.36,1-slip*slip))
    q=t+.066
    kick=.017*sin(21.9*t+phase)+.019*cos(t*36.11+5*y)
    return (x-vx*t+t*kick,y+t*vy+kick*.486*t,
            surface(x,y)-.081*scurve((y+6.397)/.734)-4.905*(q*q-.004356)+.019*sin(10.7*t+phase)*t)

def ripple(s,r,x,y,radius,lower=True,k=1):
    a=sample(r,0,tau)
    pts=[]
    for j in range(17):
        b=a+j*.177
        f=radius*(1+sample(r,-.06,.06))
        u,v=x+f*cos(b),y+.65*f*sin(b)
        pts.append((u,v,surface(u,v,lower)+.006*k))
    tube(s,"whitecap" if k>1.3 else "froth",pts,[.004*k*(.25+sin(j*pi/16)) for j in range(17)],4)

def cleave(s,seed,limit=.282,passes=2,amount=.083):
    """Bisect long shared edges, whichever adjacent face asked for it.
    The short, horizontal bedding cracks remain sharp. The soft top
    surface carries a slightly greater relief than the damp sides.
    """
    r=[seed]
    keys=list(s["keys"])
    vs=s["v"]
    for lap in range(passes):
        edges={}
        finish_faces=skin()
        def split(a,b):
            i,j=(a,b) if b>a else (b,a)
            if (i,j) in edges: return edges[(i,j)]
            x,y,z=vs[a]
            p,q,t=vs[b]
            dist=hypot(x-p,y-q,z-t)
            if dist<limit:
                edges[(i,j)]=None
                return None
            u=sample(r,.372,.628)
            relief=amount*min(.688,dist)
            xx=mix(x,p,u)+relief*sample(r,-1,1)
            yy=mix(y,q,u)+relief*sample(r,-1,1)
            h=mix(z,t,u)+relief*sample(r,-.831,.831)
            mid=len(vs)
            edges[(i,j)]=mid
            vs.append((min(EAST_BANK-.003,max(WEST_BANK+.003,xx)),yy,max(.081,h)))
            return mid
        for poly,slot,smooth in zip(s["f"],s["slots"],s["smooth"]):
            key=keys[slot]
            if len(poly)!=3:
                face(finish_faces,key,poly,smooth)
                continue
            a,b,c=poly
            i,j,k=split(a,b),split(b,c),split(c,a)
            if i is None and j is None and k is None:
                face(finish_faces,key,poly,smooth)
                continue
            if j is None or i is None:
                if i is None and j is not None:
                    a,b,c,i,j,k=b,c,a,j,k,i
                elif k is not None:
                    a,b,c,i,j,k=c,a,b,k,i,j
            if j is None:
                shards=([a,i,c],[i,b,c])
            elif k is None:
                shards=([a,i,c],[i,j,c],[i,b,j])
            else:
                shards=([a,i,k],[i,b,j],[k,j,c],[i,j,k])
            for cut in shards:
                face(finish_faces,key,cut,smooth or sample(r)<.463)
        for field in ("f","slots","smooth","keys"): s[field]=finish_faces[field]
        keys=list(s["keys"])

def furnishings():
    finishes.update({
        "burnt":("361810",.087,.459),"ebonised":("261413",.091,.481),
        "veneer":("834828",.032,.307),"heartwood":("66331f",.063,.349),
        "sapwood":("a77145",.031,.339),"stile":("69371f",.011,.448),
        "tray-iron":("26221e",.582,.365),"soot":("292320",.02,.926),
        "hearthstone":("65594c",.028,.746),"tile":("a73b2b",.019,.423),
        "ticking":("f0e4ce",.008,.912),"woven":("e1caa8",.009,.877),
        "piping":("ccb492",.008,.896),"charcoal":("51473c",.013,.934),
        "wine-cloth":("862f24",.012,.904),"ochre-cloth":("d99d39",.009,.85),
        "flame":("b54134",.012,.807),"kilim":("a5362a",.016,.865),
        "wool":("a58464",.007,.928),"carmine":("a62a1d",.306,.213),
        "cerulean":("224058",.039,.868),"shell":("dcc7a5",.018,.778),
        "faded":("e69553",.049,.76),"lapis":("315877",.17,.273),
        "amber":("976133",.236,.204),"leafgreen":("718342",.115,.23),
        "indigo":("21273d",.145,.312),"umber":("443734",.033,.592),
        "plum":("733140",.015,.786),"vellum":("dbc396",.004,.765),
        "verdigris":("285957",.144,.654),"carbon-paper":("363331",.022,.743),
    })

def timber(s,key,x0,y0,z0,x1,y1,z1,grain=0,b=.004):
    """A single cabinet member. Optional direction for narrow veneer bands
    around the front edge. Bands are inset at the end grain."""
    b=min(b,.421*min(x1-x0,y1-y0,z1-z0))
    rect(s,key,x0,y0,z0,x1,y1,z1,b)
    if grain:
        x,y=(x0+x1)*.5,(y0+y1)*.5
        if abs(grain)==1:
            y=y0 if grain==1 else y1
            for h in (z0+b*1.43,z1-b*1.51):
                rect(s,"endgrain",x0+b,y-.0007,h,x1-b,y+.0008,h+.0014)
        else:
            x=x1 if grain==2 else x0
            for h in (z0+b*1.43,z1-b*1.51):
                rect(s,"endgrain",x-.0008,y0+b,h,x+.0008,y1-b,h+.0013)

def move_skin(s,at,az=0,tilt=0,first=0):
    x,y,z=at
    co,si=cos(az),sin(az)
    u,v=cos(tilt),sin(tilt)
    for j in range(first,len(s["v"])):
        a,b,c=s["v"][j]
        t=b*u-c*v
        s["v"][j]=(x+co*a-si*t,y+si*a+co*t,z+c*u+b*v)

def cushion(s,material,p,w,d,h,az=0,tilt=0,firm=False,welt="piping",stripes=None):
    """Bias cut pillow or a stiffer seat pad. Ease toward the four corners
    makes little folds between the seam and the stuffed centre."""
    n=44 if not firm else 32
    layers=20 if not firm else 12
    power=.412 if not firm else .218
    def sp(v,g): return abs(v)**g*(-1 if v<0 else 1)
    begin=len(s["v"])
    phi=2*p[0]+1.18*p[1]
    rows=[[(0,0,-h*.5)]]
    for j in range(1,layers):
        t=pi*(j/layers-.5)
        u=cos(t)**(.817 if not firm else .351)
        v=sp(sin(t),.854 if not firm else .363)
        row=[]
        for i in range(n):
            # Half-step protects the long straight sides from a single
            # very short segment at a quadrant transition.
            a=tau*(i+.5)/n
            c,e=sp(cos(a),power),sp(sin(a),power)
            scale=1+.015*sin(6*a+phi+2*t)*cos(3*t)
            seam=exp(-abs(t)*8)
            fold=.5*sin(a*14+5*t+phi)+.26*sin(23*a-t*3)
            if not firm: scale+=.034*seam*fold+.134*seam*abs(e*c)**3
            x=w*.5*c*u*scale
            y=d*.5*e*u*scale
            z=h*.5*v*(1+.061*fold*abs(c*e)**7)
            if not firm:
                z*=1-.271*abs(c*e)**7
                z+=.024*sin(3*a+phi+t)*seam
            row.append((x,y,z))
        rows.append(row)
    rows.append([(0,0,h*.5)])
    if stripes:
        for j in range(layers):
            colour=stripes[j%len(stripes)] or material
            loft(s,colour,rows[j:j+2])
    else: loft(s,material,rows)
    if welt:
        for i in ((layers//2-1,layers//2+1) if firm else (layers//2,)):
            seam=rows[i]
            tube(s,welt,seam+seam[:1],.0022 if firm else .0037,6,False)
    move_skin(s,p,az,tilt,begin)

def footstool(s,p,w,d,key,az=0,high=True):
    a=len(s["v"])
    z=.174 if high else .078
    for side in (-1,1):
        x=w*.294*side
        timber(s,"endgrain",x-.023,-d*.372,.003,x+.022,d*.361,z)
        timber(s,"walnut",x-.019,-d*.382,.004,x+.018,d*.384,.032)
    timber(s,"heartwood",-w/2,-d/2,z-.028,w/2,d/2,z+.017,1)
    for side in (-1,1):
        timber(s,"veneer",-w/2,side*d/2-.007,z-.03,w/2,side*d/2+.006,z+.121,1)
    cushion(s,key,(0,0,z+.111),w*.972,d*.958,.204,firm=True,welt=key)
    move_skin(s,p,az,0,a)

def coffee(s,p,w,d,h,az=0):
    begin=len(s["v"])
    for side in (-1,1):
        y=d*.319*side
        timber(s,"heartwood",-w*.46,y-.024,.008,w*.46,y+.024,h-.03)
        timber(s,"stile",-w*.431,y-.043,.004,w*.431,y+.043,.024)
    timber(s,"blackwalnut",-.021,-d*.485,.014,.021,d*.485,h-.028)
    timber(s,"veneer",-w/2,-d/2,h-.036,w/2,d/2,h,2)
    timber(s,"heartwood",-w*.417,-d*.417,h*.357,w*.413,d*.417,h*.357+.026,2)
    move_skin(s,p,az,0,begin)

def carpet(s,x,y,width,length,z,az=0):
    # A flat woven rug with a separate field of stepped diamonds, ragged
    # edges, two borders and knotted fringe. Colours are interpretive.
    a=len(s["v"])
    w,d=width*.5,length*.5
    rect(s,"plum",-w,-d,.005,w,d,.014,.003)
    rect(s,"wine-cloth",.012-w,.012-d,.014,w-.012,d-.012,.016)
    rect(s,"kilim",.143-w,.143-d,.016,w-.143,d-.143,.018)
    def strip(x0,y0,x1,y1,col,z=.0186):
        solid(s,col,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)])
    def eye(x,y,g,shade,u,h=.0188):
        for j in range(-4,5):
            y0=y+g*(j-.5)*.219
            half=(5-abs(j))*g*.2
            strip(x-half,y0,x+half,y0+g*.22,shade,h)
        strip(x-g*.226,y-g*.226,x+g*.226,y+g*.226,u,h+.0009)
    r=[73811]
    for sign in (-1,1):
        for i,shade in enumerate(("faded","umber","shell","faded","wine-cloth","shell")):
            b=(.016,.027,.035,.113,.124,.137)[i]
            q=(.004,.008,.003,.006,.011,.003)[i]
            t=sign*(w-b)
            strip(t-q/2,b-d,t+q/2,d-b,shade)
            t=sign*(d-b)
            strip(b-w,t-q/2,w-b,t+q/2,shade)
        for j in range(int(length/.086)-2):
            eye(sign*(w-.074),.114-d+j*.086,.031,"faded","cerulean")
        for i in range(int(width/.086)-2):
            eye(.074-w+i*.086,sign*(d-.074),.029,"faded","plum")
        for j in range(int(width/.0095)):
            p=-w+.0095*(j+.5)
            q=sample(r,.017,.048)
            solid(s,"piping" if j%4 else "wool",[(p-.003,sign*(d-.007),.008),
                  (p+.003,sign*(d-.007),.008),(p+.007,sign*(d+q),.006),
                  (p+.002,sign*(d+q+.002),.006)][::sign])
    nx=max(2,round((width-.354)/.209))
    ny=max(2,round((length-.354)/.218))
    for j in range(ny):
        for i in range(nx-j%2):
            t=.163-w+(i+.5+.5*(j%2))*(width-.326)/nx
            u=.163-d+(j+.5)*(length-.326)/ny
            eye(t,u,.069,"plum" if (j+i)%2 else "wine-cloth","faded")
            for sign in (-1,1):
                eye(t+.085*sign,u,.014,"wool","umber")
    move_skin(s,(x,y,z),az,0,a)

def plaid(s,x,y,z,angle=0):
    # Drape follows three adjacent cushions and turns down past the edge.
    beg=len(s["v"])
    profile=curve([(-.982,-.236),(-.971,-.03),(-.908,.049),(-.522,.044),(-.326,.036),
                   (-.172,.041),(.014,.048),(.267,.028),(.412,.055),(.706,.048),
                   (.902,.041),(.939,-.051),(.958,-.14),(.972,-.243),(.991,-.308)],5)
    rows=[]
    for j in range(38):
        t=j/37
        row=[]
        for i,(dx,dz) in enumerate(profile):
            k=i/len(profile)
            r=.008*sin(16*k+4*t)+.011*sin(27*t+4.3*k)+.004*sin(44*t+8*k)
            row.append((dx+.012*cos(8*t-.63*k)+.048*t+.037*sin(t*22)*max(0,k-.678),
                        (t-.5)*.455+.022*sin(dx*4+t*2.7),dz+r))
        rows.append(row)
    for j in range(37):
        stripe="plum"
        if j in (0,4,33,36): stripe="ticking"
        if j in (11,25): stripe="wool"
        if j in (12,13,23,24): stripe="charcoal"
        loft(s,stripe,[rows[j],rows[j+1]],False)
        p=rows[j][-1]
        taper(s,"shell" if j%3 else "plum",[p,(p[0]+.015,p[1]+.006,p[2]-.042)],.0019,.0009,4)
    move_skin(s,(x,y,z),angle,0,beg)

def divan(s,p,length,az,n,lamps=(),dark=False):
    begin=len(s["v"])
    r=[2854+int(abs(p[0])*246)]
    w=length/2
    d=length/n
    timber(s,"blackwalnut",-w+.12,-.277,.05,w-.12,.289,.269)
    timber(s,"heartwood",-w,-.397,.207,w,.401,.266,1)
    timber(s,"walnut",-w+.012,.332,.242,w-.012,.378,.668,1)
    timber(s,"veneer",-w-.017,.373,.694,w+.017,.483,.735,1)
    for j in range(n+1):
        x=-w+j*d
        timber(s,"veneer",x-.019,-.378,.036,x+.019,.372,.234,1)
        if j<n:
            key="charcoal" if dark else "ticking" if j%3 else "linen"
            cushion(s,key,(x+d/2,-.009,.333),d-.009,.79,.152,0,0,True,"wool" if dark else "piping")
    striped=["wool","plum","faded",None,None,"shell","wine-cloth",None,None,"wine-cloth","wool"]
    for j in range(n):
        x=-w+j*d
        mid=x+d/2
        key=("flame","shell","wine-cloth","linen","plum","faded","charcoal")[j%7]
        if j in lamps:
            timber(s,"stile",mid-.201,.055,.409,mid+.207,.363,.67,1)
            cushion(s,"linen",(mid,-.102,.483),.417,.371,.149,firm=True,welt=None)
            continue
        if j%4==1:
            cushion(s,"woven",(mid,.213,.575),d-.015,.408,.17,.0,-1.288,True,"piping")
        elif j%4==2:
            cushion(s,"wine-cloth",(mid,.216,.562),d*.947,.336,.164,-.203,-1.247,False,
                    "wool",["wool",None,None,None,"wool","faded",None,None])
        else:
            cushion(s,key,(mid,.169,.593),d*.937,.429,.216,sample(r,-.255,.252),
                    sample(r,-1.417,-1.134),False,"wool",striped if j%7==0 else None)
        if j%4==0:
            cushion(s,"shell",(mid-.063,.056,.533),d*.717,.291,.182,-.288,-1.016,False,"piping")
    move_skin(s,p,az,0,begin)

def side_table(s,x,y,z,w=.321,d=.325):
    for i in (-1,1):
        t=x+i*.293*w
        timber(s,"heartwood",t-.019,y-d*.409,z,t+.019,y+d*.409,z+.446)
    timber(s,"blackwalnut",x-w*.413,y-.008,z+.015,x+w*.416,y+.012,z+.426)
    timber(s,"veneer",x-w/2,y-d/2,z+.42,x+w/2,y+d/2,z+.448,1)

def lounge_chair(s,p,az):
    # Upholstered arms and detached timber legs, raked seat and back.
    first=len(s["v"])
    for i in (-1,1):
        for j in (-1,1):
            x,y=i*.294,j*.253
            beam(s,"ebony",(x*1.12,y*1.236,.005),(x,y,.312),.041,.042)
            rod(s,"brass",(x*1.12,y*1.236,0),(x*1.12,y*1.236,.021),.025,12)
        beam(s,"heartwood",(.332*i,.152,.149),(.332*i,.441,.893),.064,.068)
        timber(s,"walnut",.332*i-.04,-.319,.584,.332*i+.04,.363,.62)
        cushion(s,"ticking",(.299*i,-.001,.443),.084,.721,.317,0,0,True,"woven")
    timber(s,"heartwood",-.348,-.341,.173,.348,.368,.241)
    cushion(s,"linen",(0,-.011,.304),.623,.696,.163,0,.033,True,"piping")
    cushion(s,"ticking",(0,.275,.632),.632,.587,.19,0,-1.168,True,"piping")
    cushion(s,"flame",(0,.093,.459),.416,.256,.137,.066,-1.097,False,"wine-cloth")
    move_skin(s,p,az,0,first)

def pottery(s,at,shade="porcelain",g=1,pattern=0):
    # Four profiles. Heights include the unglazed foot below the body.
    profile=[
        [(0,.003),(.037,.003),(.039,.013),(.064,.021),(.083,.058),
         (.08,.093),(.064,.114),(.056,.131),(.058,.142),(.051,.143),(.048,.123),(.041,.024),(0,.016)],
        [(0,.002),(.041,.002),(.044,.01),(.069,.036),(.079,.121),
         (.07,.163),(.043,.201),(.046,.211),(.02,.215),(.018,.207),(.024,.16),(0,.021)],
        [(0,.001),(.031,.001),(.034,.006),(.052,.033),(.063,.077),(.064,.118),
         (.061,.121),(.057,.12),(.056,.081),(.046,.035),(.024,.011),(0,.009)],
        [(0,.001),(.061,.001),(.067,.008),(.083,.009),(.099,.021),(.104,.034),
         (.099,.037),(.084,.024),(.061,.016),(0,.016)]][pattern%4]
    turn(s,shade,[(a*g,b*g) for a,b in profile],32,at)
    if pattern%4==0:
        ring(s,"brass",.058*g,.136*g,.0016*g,32,6,at)
        ring(s,"ebony",.079*g,.084*g,.0019*g,32,5,at)
        if pattern>=4:
            x,y,z=at
            for i in range(12):
                t=tau*i/12
                pts=[]
                for b in circle(0,tau,12):
                    a=t+.19*cos(b)
                    r=.082-.001*sin(b)
                    pts.append((x+r*g*cos(a),y+r*g*sin(a),z+g*(.068+.022*sin(b))))
                tube(s,"copper",pts,.002*g,5)
    elif pattern%4==2 and pattern>3:
        x,y,z=at
        tube(s,shade,[(x+g*(.059+.029*sin(t)),y,z+g*(.072+.033*cos(t)))
               for t in circle(-.267,pi+.467,18)],.0056*g,8)
    if pattern%4==3:
        ring(s,"brass-trim",.101*g,.035*g,.0016*g,32,4,at)

def bouquet(s,x,y,z,r,col="petal",g=1,n=31):
    # Staggered sprays of small flower heads on wire-thin branched stems.
    for j in range(n):
        t=tau*j/2.618
        d=sample(r,.033,.203)*g
        h=g*sample(r,.303,.413)-.51*d
        u=x+d*sin(t)
        v=y+d*cos(t)
        p=(x+.019*cos(t),y+.019*sin(t),z+.087*g)
        q=(u,v,z+h)
        taper(s,"stalk",[p,((x*.73+.27*u),(y*.73+.27*v),z+h*.61),q],.0024,.00125,5)
        if j%3==1: branch_leaf(s,p,pi/2-t,.27,.035*g,.163*g,"wax-leaf2",.317)
        for k in range(1 if col=="anther" else 5):
            a=tau*k/4+.419
            w=sample(r,.006,.034)*g
            b=(u+w*cos(a),v+w*sin(a),z+h+sample(r,.012,.041)*g)
            rod(s,"stalk",q,b,.0012,4)
            flowers(s,*b,r,col,g*(1.539 if col=="anther" else .631),8 if col=="anther" else 5)

def library(s,seed,x,y,z,length,h=.278):
    r=[seed]
    colours=("carmine","indigo","cream","heartwood","faded","umber",
             "verdigris","shell","plum","cerulean","leafgreen","vellum")
    pos=0
    while pos<length-.022:
        thick=min(sample(r,.011,.055),length-pos)
        key=colours[int(sample(r,0,len(colours)))]
        top=z+sample(r,.698,1.051)*h
        d=.689*(top-z)
        x0=x+pos
        x1=x0+thick
        v=y+sample(r,.001,.033)
        rect(s,key,x0,v,z,x1,v+d,top,.0011)
        if thick>.024:
            rect(s,"vellum",x0+.0027,v+.011,top-.003,x1-.0027,v+d-.004,top+.0006)
        for j in range(3 if thick>.035 else 1):
            a=top-(.164+.046*j)*h
            rect(s,"shell" if j%2 else "brass-trim",x0+.003,v-.001,a,x1-.004,v+.001,a+.003)
        pos+=thick+.001

def carafe(s,x,y,z,key,h):
    # Thin-lipped bottle, paper label, neck ring, stopper.
    g=h/.302
    turn(s,key,[(a*g,b*g) for a,b in [(0,.002),(.033,.002),(.036,.009),(.036,.178),
        (.033,.193),(.016,.219),(.013,.23),(.012,.287),(.015,.29),
        (.015,.296),(.011,.296),(.01,.287),(0,.282)]],21,(x,y,z))
    drum(s,"tarnish",.013*g,.29*g,.303*g,19,(x,y,z),.002)
    turn(s,"vellum",[(.0364*g,.044*g),(.0364*g,.118*g)],21,(x,y,z))
    for i in range(4):
        xx=.012 if i else .018
        box(s,"wine-cloth" if i==0 else "burnt",(x,y-.0369*g,z+.095*g-i*.009),
            (xx*g,.001,.0052 if not i else .0026))

def china(s,x,y,z,r=.117,series=0):
    # A plate against the wall. Separate coloured slip, glaze and gold rim.
    first=len(s["v"])
    pottery(s,(0,0,0),"porcelain",r/.104,3)
    key=("carmine","lapis","brass-trim","leafgreen")[series%4]
    for v in (.444,.759):
        ring(s,key,r*v,.017 if v<.5 else .023,.0028,39,5)
    drum(s,"brass",r*.143,.014,.02,21)
    for i in range(11):
        a=tau*i/11
        oval(s,key,radial(a,r*.568,.019),(r*.063,r*.071,.0027),6,3)
        oval(s,key,radial(a,r*.864,.03),(r*.047,r*.066,.0031),6,3)
    move_skin(s,(x,y,z+r*.986),0,1.389,first)

def spindle(s,a,b,key="heartwood"):
    # Eight changes of diameter along the diagonal of a turned chair leg.
    path=[]
    rr=[]
    for t,r in ((0,.011),(.013,.016),(.04,.016),(.048,.011),(.069,.013),
                (.357,.011),(.616,.014),(.858,.018),(.896,.022),(.954,.019),(1,.017)):
        path.append(tuple(q+t*(u-q) for q,u in zip(a,b)))
        rr.append(r)
    tube(s,key,path,rr,10)

def chair(s):
    y=.191
    for side in (-1,1):
        x=side*.185
        spindle(s,(1.121*x,-.207,.003),(x,-.175,.393))
        spindle(s,(1.269*x,.277,.003),(x,.15,.393))
        spindle(s,(x,.15,.393),(x,.245,.838))
        spindle(s,(1.034*x,-.184,.17),(x,.209,.163))
        oval(s,"ebony",(x,.247,.849),(.018,.018,.029),11,6)
    for x in (-.11,-.066,0,.066,.11):
        rod(s,"walnut",(x,y,.454),(x,y+.046,.765),.009,10)
    for z in (.674,.716,.759,.806):
        yy=.21+.161*(z-.65)
        box(s,"heartwood",(0,yy,z),(.363,.023,.028),0,.005,-.166)
    for sign in (-1,1):
        timber(s,"veneer",-.187,sign*.173-.017,.347,.186,sign*.173+.017,.392)
    slab(s,"heartwood",-.218,-.209,.218,.203,.368,.413,.017,.063)
    cushion(s,"wine-cloth",(0,-.008,.435),.429,.398,.081,0,0,True,"flame")
    for j in (-1,1):
        t=j*.184
        tube(s,"wine-cloth",curve([(t,.111,.447),(t,.185,.452),(t+j*.025,.191,.437),
             (t+.029*j,.157,.43),(t,.143,.451),(t-j*.049,.187,.413)],4),.006,7)

def setting(s,x,y,z):
    pottery(s,(x,y,z),"umber",1.228,3)
    pottery(s,(x,y,z+.017),"ivory",.901,3)
    pottery(s,(x,y,z+.037),"porcelain",.833,3)
    for d in (-1,1):
        rect(s,"charcoal",x-.096,y+d*.164-.037,z+.004,x+.083,y+d*.164+.037,z+.012,.003)
        p=y+d*.164
        rod(s,"steel",(x-.101,p,z+.017),(x+.052,p,z+.017),.005,9)
        oval(s,"steel",(x-.072,p,z+.018),(.035,.007,.002),11,6)
        if d==1:
            for i in range(4):
                yy=p+.0055*i-.00825
                rod(s,"steel",(x+.04,p,z+.017),(x+.053,yy,z+.018),.0017,6)
                rod(s,"steel",(x+.053,yy,z+.018),(x+.087,yy,z+.021),.0015,6)
        else:
            slab(s,"steel",x+.018,p-.006,x+.098,p+.007,z+.016,z+.02,.001,.006)
    # Tulip glass. Do not close over the opening at the rim.
    turn(s,"flint",[(0,.001),(.032,.001),(.033,.004),(.007,.006),(.0027,.02),
        (.0024,.077),(.007,.082),(.026,.095),(.038,.128),(.034,.161),(.032,.161),
        (.036,.13),(.024,.099),(.01,.087),(0,.086)],24,(x+.176,y+.056,z))

def door(s,x,y,z,span,h,az=0,angle=0,solid_panel=True,shade="veneer"):
    # Local +x along the threshold and +y into the room. With rotation,
    # the door swings away from the front jamb and clears the reveal.
    base=len(s["v"])
    for a in (0,span):
        timber(s,"heartwood",a-.029,-.077,-.011,a+.029,.077,h+.031)
        timber(s,"burnt",a-.034,-.083,.003,a+.034,-.069,h+.047)
    timber(s,"heartwood",-.028,-.078,h-.019,span+.029,.073,h+.037,1)
    rect(s,"brass-trim",.021,-.068,-.004,span-.022,.066,.007,.002)
    leaf=len(s["v"])
    if solid_panel:
        timber(s,shade,.033,-.022,.01,span-.033,.021,h-.023)
        for j in range(6):
            p=.061+j*(span-.116)/6
            for k in (-1,1):
                rect(s,"heartwood" if j%2 else "walnut",p,.022*k-.001,.013,
                     p+.0024,.022*k+.001,h-.026)
        rect(s,"tarnish",.044,-.024,.019,span-.049,-.022,.144)
    else:
        steel_window(s,(.035,0,span-.035,0),.039,h-.039,1,(),(0,))
    for z0 in (.214,.979,h-.177):
        drum(s,"copper",.009,z0-.04,z0+.041,16,(.036,-.026,0),.001)
    if solid_panel:
        for j in (-1,1):
            v=span-.108
            rod(s,"tarnish",(v,0,.963),(v,j*.037,.963),.026,21)
            rod(s,"brass",(v,.029*j,.963),(v,.07*j,.963),.011,14)
            pipe(s,"brass-trim",[(v,.069*j,.963),(v-.019,.08*j,.963),
                (v-.117,.08*j,.963),(v-.122,.067*j,.963)],.009,11)
    move_skin(s,(.031*(1-cos(angle)),0,0),angle,0,leaf)
    move_skin(s,(x,y,z),az,0,base)

def writing_desk(s,x,y,z,width,depth,az=0):
    first=len(s["v"])
    w,d=width/2,depth/2
    timber(s,"walnut",-w,-d,.723,w,d,.765,1,.006)
    for x0 in (-w+.053,w-.324):
        for u in (x0,x0+.239): timber(s,"heartwood",u,-d+.064,.013,u+.026,d-.013,.728)
        for h in (.07,.331,.566):
            timber(s,"veneer",x0+.015,-d+.019,h,x0+.249,d-.013,h+.022,1)
        for j in range(2):
            timber(s,"stile",x0+.026,-d+.043,.586+j*.064,x0+.237,-d+.062,.646+j*.064,1)
            rod(s,"brass",(x0+.156,-d+.044,.62+j*.064),(x0+.156,-d+.021,.62+j*.064),.007,10)
        library(s,246+int(113*x0),x0+.031,-d+.052,.095,.203,.204)
    timber(s,"heartwood",-.374,.061,.466,.374,.084,.722)
    box(s,"charcoal",(.078,0,.767),(.56,.353,.004),-.055,.001)
    for i in range(6):
        box(s,"vellum" if i else "burnt",(-.066,-.061,.772+i*.002),
            (.228,.268,.0016),.087+i*.0025)
    rod(s,"ebony",(.099,-.076,.787),(.111,.076,.787),.0048,9)
    move_skin(s,(x,y,z),az,0,first)

def inside_stair(s,x0,x1,y0,y1,z0,z1,n,seed,round_nose=True):
    # Square risers with cleft nosings. The lower run turns outward on
    # its open side and the upper run starts behind a recessed shelf.
    r=[seed]
    v=1 if x1>x0 else -1
    rise=(z1-z0)/n
    run=(x1-x0)/(n-1)
    for j in range(n):
        x=x0+j*run
        z=z0+(j+1)*rise
        d=min(y1-y0,.108 if round_nose else .041)
        t=x-.031*v
        u=x+run-.021*v if j<n-1 else x+.06*v
        facepts=[(t,y1)]
        for i in range(1,15):
            f=i/15
            y=y1-f*(y1-y0-d)
            facepts.append((t+sample(r,-.009,.009),y))
        for a in circle(0,pi/2,11):
            facepts.append((t+v*d*(1-cos(a)),y0+d*(1-sin(a))))
        facepts.extend([(u,y0),(u,y1)])
        k="flag"+str(int(sample(r,0,10)))
        prism(s,k,facepts[::v],z-.069,z-.003)
        for i,(p,q) in enumerate(zip(facepts,facepts[1:])):
            dx,dy=q[0]-p[0],q[1]-p[1]
            if i==len(facepts)-2: continue
            g=sample(r,.006,.017)
            zz=z-sample(r,.029,.06)
            a=(p[0],p[1],zz)
            b=(q[0],q[1],zz)
            c=(p[0]+dx*.41-g*v,p[1]+dy*.41-.007,zz-.009)
            solid(s,"bed4",[a,c,b][::v])
            solid(s,k,[b,c,(p[0]+dx*.571,p[1]+dy*.571,zz+.013)][::v])
        rect(s,"undercoat",min(u,x),y0+.019,z-rise-.135,max(u,x),y1,z-.064)
        rect(s,"pit2",min(t+.041*v,u),y0+.033,z-rise-.008,max(t+.041*v,u),y1-.007,z-.055,.007)
        edge=t+v*.071
        rect(s,"groove",edge-.01,y0+.049,z-.074,edge+.019,y1-.021,z-.064)
    beam(s,"cream",(x0+run,(y0+y1)/2,z0-.055),(x1+run*.211,(y0+y1)/2,z1-.284),y1-y0-.046,.194)

def low_rail(s,pts,h,shade="red"):
    for j,z in enumerate((.129,.299,.478,.661,.842)):
        path=[(x,y,h+z) for x,y in pts]
        ribbon(s,shade,pts,.029,h+z,.024)
        ribbon(s,"edge",pts,.033,h+z-.019,.005)
    ribbon(s,"walnut",pts,.049,h+.864,.023)
    for x,y in pts:
        rect(s,"red",x-.012,y-.011,h-.047,x+.011,y+.013,h+.845,.002)
        rect(s,"edge",x-.029,y-.024,h-.012,x+.031,y+.026,h+.012,.003)

def cosy_bed(s,p,width=1.428,length=1.986,az=0,fabric="plum",cover=True):
    k=len(s["v"])
    w=width/2
    d=length/2
    timber(s,"blackwalnut",-w+.066,-d+.103,.046,w-.065,d,.196,1)
    timber(s,"veneer",-w-.021,-d+.004,.153,w+.021,d+.019,.236,1)
    for u in (-w+.13,w-.13):
        for v in (-d+.164,d-.139):
            timber(s,"stile",u-.054,v-.053,.002,u+.05,v+.051,.15)
    cushion(s,"linen",(0,0,.327),width,length,.264,firm=True,welt="woven")
    timber(s,"walnut",-w-.013,d-.027,.175,w+.011,d+.056,.756,1)
    timber(s,"veneer",-w-.037,d-.078,.751,w+.037,d+.069,.786,1)
    n=2 if width>1.27 else 1
    for j in range(n):
        u=(j-(n-1)/2)*width*.468
        cushion(s,"ticking",(u,d-.279,.497),width/(n+.19),.471,.165,
                .045-.081*j,.256,False,"ticking")
    if not cover:
        move_skin(s,p,az,0,k)
        return
    # Soft edge over two sides and the foot. The two stripes in a pair
    # meet at the same bend across the drop and along the selvedge.
    end=d-.559
    across=[(-w-.057,.039),(-w-.064,.126),(-w-.031,.272),(-w-.014,.393),(-w+.018,.448)]
    across+=circle(-w+.078,w-.078,27)
    across=[(q,.465) if isinstance(q,(float,int)) else q for q in across]
    across.extend([(w-.018,.448),(w+.014,.393),(w+.031,.272),(w+.064,.126),(w+.057,.04)])
    path=[(-d-.018,-.363),(-d-.023,-.234),(-d+.003,-.1),(-d+.046,-.026)]
    path.extend((v,0) for v in circle(-d+.115,end,26))
    field=[]
    for j,(y,rise) in enumerate(path):
        row=[]
        for i,(x,z) in enumerate(across):
            f=max(0,1-z/.463)
            wave=.011*sin(y*18+2.77*x)+.0045*sin(31*x-4*y)+.0021*cos(x*41+y*21)
            row.append((x+f*.022*sin(24*y+x),y+abs(rise)*.027*cos(x*17),
                z+rise*(1-f)+wave))
        field.append(row)
    base=len(s["v"])
    for row in field: s["v"].extend(row)
    m=len(across)
    for j in range(len(path)-1):
        for i in range(m-1):
            b=base+i+j*m
            tone=fabric
            if j>23: tone="wool"
            elif i%9 in (0,2) and j%8 in (1,3): tone="shell"
            elif i%9 in (0,2) or j%8 in (1,3): tone="wool" if i%9!=0 else "charcoal"
            face(s,tone,[b,b+1,b+m+1,b+m],True)
    for row in (field[0],field[-1],field[-4]):
        tube(s,"wool",row,.004,6)
    move_skin(s,p,az,0,k)

def desk_lamp(s,x,y,z,az=0,wide=False):
    k=len(s["v"])
    r=.124 if wide else .088
    slab(s,"veneer",-r,-r,r,r,.004,.029,.005,.009)
    rect(s,"heartwood",-r+.016,-r+.016,.023,r-.016,r-.016,.045,.004)
    for y0 in (-.042,.041):
        rect(s,"walnut",-.014,y0-.01,.044,.019,y0+.011,.312,.002)
    # Triangular hood is made of two folded oak boards.
    L=.438 if wide else .354
    for side in (-1,1):
        box(s,"veneer",(0,side*.046,.291),(L*2,.13,.014),0,.002,-side*.747)
        rect(s,"sapwood",-L,side*.095-.005,.237,L,side*.095+.005,.251,.002)
        for x0 in (-L+.064,L-.064):
            rod(s,"tarnish",(x0,.049*side,.279),(x0,.049*side,.185),.0019,9)
            oval(s,"tarnish",(x0,.049*side,.184),(.005,.005,.008),9,5)
    rod(s,"diffuser",(-L+.039,0,.276),(L-.039,0,.276),.021,16)
    move_skin(s,(x,y,z),az,0,k)

def fireside(s,x,y,z,w,az=0):
    k=len(s["v"])
    rect(s,"soot",-w/2,.054,.013,w/2,.451,.674)
    for i in range(13):
        u=(i-6)*w/14
        rect(s,"tray-iron",u-.011,-.166,.089,u+.011,.296,.111,.003)
    for y0 in (-.119,.214):
        for x0 in (-w*.41,w*.41):
            rod(s,"steel",(x0,y0,.082),(x0,y0,.001),.012,10)
        rect(s,"steel",-w*.47,y0-.013,.064,w*.47,y0+.013,.091,.003)
    r=[923]
    for i in range(6):
        u=sample(r,-.079,.076)
        t=sample(r,.21,.34)
        v=(i%3)*.092-.091
        z0=.162+.094*(i//3)
        v1=v+.092*sin(i*2.453)
        h=(u-t,v,z0)
        q=(u+t,v1,z0+sample(r,-.032,.037))
        rod(s,"bark" if i%2 else "cedar",h,q,.061,11)
        for start,sign in ((h,-1),(q,1)):
            tip=tuple(start[q0]+sign*.003*(q0==0) for q0 in range(3))
            rod(s,"oak",start,tip,.055,13)
            rod(s,"endgrain",tip,(tip[0]+sign*.002,tip[1],tip[2]),.027,11)
    move_skin(s,(x,y,z),az,0,k)

def butterfly(s,at,az):
    # Folded leather saddle. The membrane sits inside a continuously
    # bent wire stand, with four leather corner socks over the steel.
    first=len(s["v"])
    def pt(u,t):
        w=.251+.065*cos(pi*t*2)
        y=-.278+t*.593-.088*sin(pi*t)
        z=.315+.55*t**2.31+.072*cos(2*pi*t)
        z+=u*u*(.107-.059*sin(pi*t))
        z-=.036*(1-u*u)*sin(pi*t)+.004*sin(3.3*u+4.1*t)
        return u*w,y,z
    rows=[[pt(u,t) for u in circle(-1,1,31)] for t in circle(0,1,29)]
    loft(s,"woven",rows,False)
    for j in (0,-1):
        tube(s,"umber",[row[j] for row in rows],.0042,9)
        tube(s,"umber",rows[j],.0042,9)
    for i in (-1,1):
        p,q=pt(i,0),pt(-i,1)
        a=(-i*.247,.19,.028)
        b=(-i*.201,-.249,.036)
        tube(s,"tray-iron",curve([p,(.304*i,-.254,.413),(-i*.196,.139,.051),a,
             (-i*.228,.209,.052),q],3),.0061,10)
        tube(s,"tray-iron",curve([q,(-i*.285,.229,.779),b,
             (-i*.177,-.246,.013),(.191*i,-.239,.023),p],4),.0057,10)
        if i==1: tube(s,"tarnish",[pt(0,t) for t in circle(0,1,33)],.0022,6)
        for v in (p,q): oval(s,"umber",v,(.012,.018,.013),11,7)
    for j in range(first,len(s["v"])):
        x,y,z=s["v"][j]
        s["v"][j]=(x*1.117,y,z*.814)
    move_skin(s,at,az,0,first)

def barrel_chair(s,x,y,z,az):
    # Quarter-cut staves sit between a bent kick rail and the one-piece
    # arm. At the ends the arm folds down into the front legs.
    first=len(s["v"])
    def rail(z0,z1,r,t,a,b,key):
        profile=[]
        for u,v,angle in ((r-t+.004,z0+.004,pi),(r-.004,z0+.004,-pi/2),
                          (r-.004,z1-.004,0),(r-t+.004,z1-.004,pi/2)):
            for phi in circle(angle,angle+pi/2,4):
                profile.append((u+.004*cos(phi),v+.004*sin(phi)))
        rows=[[(d*sin(p),d*cos(p),h) for d,h in profile] for p in circle(a,b,44)]
        loft(s,key,rows,smooth=True)
        solid(s,key,rows[0][::-1])
        solid(s,key,rows[-1])
    rail(.013,.082,.287,.037,-pi/2,pi/2,"heartwood")
    rail(.371,.408,.281,.034,-pi/2,pi/2,"blackwalnut")
    rail(.644,.684,.289,.047,-pi/2,pi/2,"veneer")
    rail(.675,.823,.291,.031,-1.193,1.193,"heartwood")
    for a in circle(-1.515,1.515,17):
        box(s,"heartwood",(.265*sin(a),.265*cos(a),.361),(.027,.023,.583),-a,.0037)
    for x0 in (-.263,.263):
        timber(s,"veneer",x0-.023,-.213,.645,x0+.023,.019,.684)
        timber(s,"heartwood",x0-.017,-.209,.006,x0+.017,-.172,.659)
        timber(s,"stile",x0-.019,-.209,.019,x0+.019,.009,.072)
        timber(s,"blackwalnut",x0-.02,-.197,.363,x0+.019,.013,.401)
    drum(s,"walnut",.251,.341,.397,44,(0,-.011,0),.007)
    oval(s,"ochre-cloth",(0,-.013,.421),(.246,.236,.063),36,17)
    ring(s,"flame",.239,.422,.0038,49,7,(0,-.013,0))
    move_skin(s,(x,y,z),az,0,first)

def wood_wardrobe(s,x,y,z,w,d,h,n=4,az=0):
    k=len(s["v"])
    rect(s,"heartwood",0,.064,.017,w,d,h)
    for i in range(n):
        u=w*i/n
        timber(s,"veneer" if i%2 else "walnut",u+.003,.039,.076,u+w/n-.003,.075,h-.227,1)
        timber(s,"veneer",u+.003,.041,h-.221,u+w/n-.003,.074,h-.029,1)
        a=u+(w/n-.029 if i%2==0 else .029)
        b=min(.926,h-.138)
        rod(s,"brass",(a,.04,b),(a,.014,b),.0076,12)
        drum(s,"tarnish",.009,b-.077,b+.016,10,(a,.014,0),.001)
    move_skin(s,(x,y,z),az,0,k)

def slat_blind(s,x0,x1,y,h0,h1,locations,n=31,angle=.161):
    rect(s,"blackwalnut",x0,y-.051,h1-.056,x1,y+.049,h1+.007,.004)
    step=(h1-h0-.076)/n
    for i in range(n):
        z=h0+.022+i*step
        box(s,"cream",((x0+x1)/2,y,z),(x1-x0,.072,.0039),0,.0015,angle)
    rect(s,"linen",x0,y-.036,h0,x1,y+.034,h0+.013,.003)
    for x in locations:
        for q in (-1,1):
            y0=y+.037*q
            rect(s,"woven",x-.018,y0-.0017,h0,x+.018,y0+.0017,h1)
        for i in range(n):
            rod(s,"ticking",(x,y-.037,h0+.013+i*step),(x,y+.037,h0+.022+i*step),.001,5)
    for off in (.02,.038):
        rod(s,"wool",(x0+off,y+.042,h1-.026),(x0+off,y+.04,h0+.421),.0019,7)
        oval(s,"tarnish",(x0+off,y+.04,h0+.406),(.007,.007,.021),9,6)

def porcelain_bowl(s,cx,cy,z,rw,rd,t,key="porcelain",base=.276,offset=0):
    # A rectangular lip fades to an oval around the outlet.
    ribs=[]
    for f,h,p in ((.641,.014,.768),(.946,.316,.711),(.976,.914,.666),
                  (1,.965,.636),(.992,1,.65),(.916,1,.645),(.866,.961,.671),
                  (.815,.479,.703),(.748,.267,.798),(.665,.181,.87),
                  (base,.157,.966),(.122,.126,1),(.0,.121,1)):
        loop=[]
        for j in range(56):
            a=tau*j/56
            x=cos(a)
            y=sin(a)
            loop.append((cx+(1 if x>0 else -1)*abs(x)**p*f*rw,
                         cy+(1 if y>0 else -1)*abs(y)**p*f*rd+offset*(1-f),z+h*t))
        ribs.append(loop if f else loop[:1])
    loft(s,key,ribs)
    drum(s,"chrome",.024,z+.132*t,z+.132*t+.004,23,(cx,cy+offset,0),.001)
    ring(s,"tin",.024,z+.132*t+.004,.002,24,6,(cx,cy+offset,0))
    for j in range(6):
        a=tau*j/6
        drum(s,"soot",.0024,z+.132*t+.004,z+.132*t+.0048,8,
             (cx+.012*cos(a),cy+offset+.012*sin(a),0))

def taps(s,x,y,z):
    for j in (-1,1):
        u=x+.101*j
        turn(s,"chrome",[(.009,.004),(.023,.004),(.024,.013),
             (.011,.022),(.006,.049),(.019,.051),(.018,.063),(0,.063)],20,(u,y,z))
        drum(s,"lapis" if j<0 else "red",.009,z+.063,z+.066,16,(u,y,0))
        for ang in (.04,pi/2+.04):
            rod(s,"chrome",(u-.041*cos(ang),y-.041*sin(ang),z+.052),
                (u+.041*cos(ang),y+.041*sin(ang),z+.052),.0052,10)
    tube(s,"chrome",curve([(x,y,z),(x,y,z+.089),(x,y-.038,z+.108),
             (x,y-.137,z+.108),(x,y-.158,z+.091),(x,y-.16,z+.076)],4),.011,15)
    drum(s,"chrome",.022,z,z+.013,24,(x,y,0),.002)

def sink(s,x,y,z,az,mirror=True):
    # Local wall lies on y=0 with the user on the negative side.
    k=len(s["v"])
    porcelain_bowl(s,0,-.324,.608,.308,.221,.209,offset=.039)
    slab(s,"porcelain",-.305,-.139,.305,.004,.763,.821,.012,.034)
    slab(s,"porcelain",-.307,-.031,.307,.006,.789,.887,.009,.017)
    taps(s,0,-.079,.821)
    for u in (-.164,.164):
        rod(s,"chrome",(u,-.432,.003),(u,-.432,.685),.011,15)
        drum(s,"tin",.019,.003,.023,17,(u,-.432,0),.004)
    tube(s,"chrome",curve([(0,-.284,.646),(0,-.284,.414),(0,-.212,.394),
         (0,-.201,.429),(0,-.15,.461),(0,-.015,.461)],5),.021,15)
    if mirror:
        rect(s,"chrome",-.313,-.03,1.017,.311,.007,1.826,.006)
        rect(s,"tin",-.302,-.033,1.032,.299,-.029,1.812,.001)
        rect(s,"celadon",-.321,-.129,1.01,.311,.002,1.022,.003)
        rod(s,"diffuser",(-.25,-.069,1.885),(.25,-.069,1.885),.022,21)
        for u in (-.258,.258):
            rect(s,"tin",u-.016,-.103,1.851,u+.016,.009,1.918,.004)
    move_skin(s,(x,y,z),az,0,k)

def wc(s,x,y,z,az):
    k=len(s["v"])
    slab(s,"porcelain",-.201,-.164,.201,.009,.343,.683,.013,.044)
    slab(s,"porcelain",-.216,-.178,.216,.01,.681,.704,.009,.029)
    rod(s,"chrome",(-.096,-.18,.649),(-.161,-.18,.651),.007,10)
    slab(s,"porcelain",-.119,-.504,.119,-.083,.013,.24,.028,.109)
    oval(s,"porcelain",(0,-.355,.298),(.186,.288,.132),31,12)
    slab(s,"porcelain",-.18,-.647,.181,-.191,.359,.393,.014,.171)
    slab(s,"cream",-.179,-.655,.174,-.172,.397,.417,.009,.154)
    move_skin(s,(x,y,z),az,0,k)

def apron_bath(s,x,y,z,w,d,az=0):
    k=len(s["v"])
    slab(s,"porcelain",0,0,w,d,.012,.123,.019,.063)
    # Only the edge below the lip is solid above the sill.
    for a,b,u,v in ((.011,.014,.066,d),(.061,.006,w-.012,.066),
                    (w-.078,.054,w-.005,d),(.061,d-.114,w-.057,d)):
        rect(s,"porcelain",a,b,.114,u,v,.442,.008)
    porcelain_bowl(s,w/2,d*.48,.052,w/2,d*.473,.449,base=.42,offset=d*.274)
    slab(s,"porcelain",.023,d-.131,w-.033,d,.421,.499,.014,.029)
    taps(s,w/2,d-.057,.5)
    rod(s,"tin",(w*.5,d-.04,.549),(w*.5,d-.04,1.813),.009,11)
    tube(s,"chrome",curve([(w*.5,d-.04,1.799),(w*.5,d-.04,1.856),
         (w*.5,d-.111,1.887),(w*.5,d-.256,1.851)],4),.011,13)
    turn(s,"chrome",[(0,.079),(.011,.078),(.011,.063),(.064,.025),
          (.073,.019),(.073,.006),(.067,.004),(0,.012)],31,(w/2,d-.24,1.771))
    for j in range(2):
        ring(s,"tin",.022+.016*j,1.784,.002,21,5,(w/2,d-.24,0))
    move_skin(s,(x,y,z),az,0,k)

def elbow(t,r,z):
    return ELBOW[0]-r*sin(t),ELBOW[1]-r*cos(t),z

def fan(t,r,z):
    return KNEE[0]+r*cos(t),KNEE[1]+r*sin(t),z

def walk_point(around_knee,t,r,z):
    return fan(t,r,z) if around_knee else elbow(t,r,z)

def curved_shelf(s,around_knee,key,geom,lo,hi,inset=.026,n=0):
    # Filleted annulus sector with separate soffit and top normals.
    a,b,r0,r1=geom
    n=n or max(6,int((b-a)*r1/.074))
    f=min(inset,(r1-r0)*.456,(hi-lo)*.47)
    row=[]
    for r,z,p in ((r0+f,lo+f,pi),(r1-f,lo+f,-pi/2),(r1-f,hi-f,0),(r0+f,hi-f,pi/2)):
        for t in circle(p,p+pi/2,6):
            row.append((r+f*cos(t),z+f*sin(t)))
    path=[[walk_point(around_knee,t,r,z) for r,z in row] for t in circle(a,b,n+1)]
    if around_knee: path.reverse()
    loft(s,key,path)
    solid(s,key,path[0][::-1])
    solid(s,key,path[-1])

def curved_wall(s,around_knee,geom,lo,hi,seed,cap=.086):
    a,b,r0,r1=geom
    r=[seed]
    n=max(5,int((b-a)*r1/.108))
    curved_shelf(s,around_knee,"mortar",(a,b,r0+.076,r1-.074),lo,hi-cap,.004,n)
    z=lo
    while z<hi-cap-.009:
        h=min(hi-cap,z+sample(r,.047,.163))
        if hi-cap-h<.047: h=hi-cap
        for j,radius in enumerate((r0+.037,r1-.036)):
            t=a
            while t<b-.003:
                end=min(b,t+sample(r,.174,.649)/radius)
                if b-end<.089/radius: end=b
                p=walk_point(around_knee,t,radius,z)[:2]
                q=walk_point(around_knee,end,radius,z)[:2]
                if (j==1)==(not around_knee): p,q=q,p
                chipped(s,pitkey(r),r,p,q,z,h,.117,sample(r,.022,.052),True)
                t=end
        z=h
    t=a
    while t<b-.003:
        end=min(b,t+sample(r,.491,.923)/r1)
        if b-end<.22/r1: end=b
        curved_shelf(s,around_knee,pitkey(r),(t+.001,end-.001,r0-.027,r1+.024),
                     hi-cap-.003,hi,.009,7)
        t=end

def wedge_step(s,around_knee,geom,z,bottom,seed):
    # A rough sandstone tread. Split large landings radially into flags.
    a,b,r0,r1=geom
    n=max(4,round((b-a)*r1/.12))
    curved_shelf(s,around_knee,"bed7",geom,bottom,z-.006,.003,n)
    r=[seed]
    m=max(1,round((b-a)*r1/.638))
    rings=max(1,round((r1-r0)/.763))
    for i in range(m):
        t=a+(b-a)*i/m
        u=a+(b-a)*(i+1)/m
        for j in range(rings):
            a0=r0+(r1-r0)*j/rings
            a1=r0+(r1-r0)*(j+1)/rings
            key="flag"+str(int(sample(r,0,10)))
            lip=.021 if i==0 else -.001
            p=t-lip/(.5*(r0+r1))
            curved_shelf(s,around_knee,key,(p,u-.001,a0+.002,a1-.002),z-.083,z,.006,7)
            for k in range(7):
                d=sample(r,a0+.036,a1-.036)
                x=sample(r,.023,.083)
                y=sample(r,.003,.022)
                z1=z-sample(r,.014,.069)
                solid(s,key,[walk_point(around_knee,p,d-x,z1-.006),walk_point(around_knee,p-y/d,d,z1-.008),
                     walk_point(around_knee,p,d+x,z1+.001),walk_point(around_knee,p,d+.011,z1+.014)])

def spring_line(offset,z):
    # Run counterclockwise around four subtly different bends, with a
    # longer radius where the spring turns toward the lower house.
    l,b,r,t=SPRING_X,SPRING_Y,SPRING_X+SPRING_W,SPRING_Y+SPRING_D
    path=[]
    for i,(x,y,radius) in enumerate(((r,t,.798),(l,t,.551),(l,b,1.061),(r,b,.987))):
        cx=x-radius*(1 if i in (0,3) else -1)
        cy=y-radius*(1 if i in (0,1) else -1)
        for a in circle(i*pi*.5,(i+1)*pi*.5,31):
            path.append((cx+cos(a)*(radius+offset),cy+sin(a)*(radius+offset),z))
    return path

def leaf_colours():
    # Mixed deciduous woods in early autumn. Evergreen understory stays
    # green even where the oaks at the edge of the clearing are turning.
    for j,row in enumerate([
        ("304528","40572c","637732","8c983a","b1a93d"),
        ("363c1b","5c622a","92922f","b6a543","d59830"),
        ("51431c","847226","c18e2f","dcae43","ddc465"),
        ("253e26","355535","4d6733","687f35","9ba442"),
        ("58421e","81431e","ac5e28","c6853c","d5a037"),
        ("263b29","284630","365632","557239","688548"),
        ("192c22","213d2a","32583c","446446","5b7852")]):
        for i,c in enumerate(row):
            finishes["woods"+str(j*5+i)]=(c,0,.631 if j<5 else .485)
    for i,c in enumerate(("423b30","514737","69604d","807663","3a362d","625a4f","8a8168")):
        finishes["bole"+str(i)]=(c,.014,.887)

def twig_leaf(s,p,ang,w,d,h,key,roll):
    # A simple folded lance. The spine is raised at the petiole, and
    # the tip has a different tangent from the base.
    x,y,z=p
    u,v=cos(ang)*d,sin(ang)*d
    a,b=cos(ang)*w,sin(ang)*w
    n=len(s["v"])
    s["v"].extend([p,(x+u*.454+b,y+v*.454-a,z+h*.55+roll*w),
        (x+u*.47,y+v*.47,z+h*.51+d*.172),
        (x+u,y+v,z+h),(x+u*.511-b,y+v*.511+a,z+h*.616-roll*w)])
    for i,j in [(0,1),(1,3),(3,4),(4,0)]:
        face(s,key,[n+i,n+j,n+2],True)

def stalks(s,start,end,j,r,group,scale,spread):
    # A fan of branchlets from one shoot, with paired, tilted leaves.
    for k in range(4):
        a=j+(k%2-.52)*sample(r,1.39,3.702)
        u=sample(r,.268,.597)*scale
        p=tuple(mix(start[b],end[b],.351+.187*k) for b in range(3))
        q=(p[0]+cos(a)*u,p[1]+sin(a)*u,p[2]+sample(r,-.124,.45)*scale)
        taper(s,"bole1",[p,q],.007,.003,4)
        tint=int(sample(r,.1,2.36))
        for i in range(7):
            t=i/7
            m=i%2
            b=a+(m-.5)*sample(r,1.357,3.285)
            c=tuple(mix(p[f],q[f],t) for f in range(3))
            e=sample(r,.105,.226)*spread
            for k0 in (0,1):
                offset=k0*1.888-1
                h=e*sample(r,-.82,.81)
                key="woods"+str(group*5+min(4,tint+int(sample(r,0,2.889))))
                twig_leaf(s,c,b+offset,e*sample(r,.226,.371),e,h,key,sample(r,-1.56,1.56))

def trunk_offset(st,t):
    sway,lean,zmax=st
    f=scurve((t-.206)/.63)
    return (sway*f+.187*sin(t*9.24)*f,lean*f+.163*sin(t*7.81)*f,zmax*t)

def split_trunk(s,r,zmax,radius,sway,lean,trunk_key=1):
    # Fluting is continuous across rings. A few crevices flare down to
    # tapering structural roots that fan out between the rocks.
    n=32
    flutes=[sample(r,-.092,.091)+sin(i*2.017)*.041 for i in range(n)]
    last=0
    for j in range(41):
        t=(j-1)/39
        x,y,z=trunk_offset((sway,lean,zmax),t)
        w=radius*(1.037-.95*t**2 if t>0 else 1.63)
        w*=1+.319*exp(-max(0,t)*81)
        row=[]
        for i in range(n):
            a=tau*i/n+.08*sin(t*5.15)
            h=w*(1+flutes[i]+.035*sin(i*2.336+j*1.1)+.22*sin(i*.92)*exp(-max(0,t)*34))
            row.append((x+h*cos(a),y+h*sin(a),z+.029*sin(i*7.59+t*5.87)))
        first=len(s["v"])
        s["v"].extend(row)
        if j>0:
            for i in range(n):
                k=(i+1)%n
                key=trunk_key if flutes[k]>-.053 else 4
                face(s,"bole"+str(key),[last+i,last+k,first+k,first+i],True)
        last=first
    for i in range(9):
        a=tau*(i+sample(r,0,.376))/9
        w=radius*sample(r,2.441,4.872)
        pts=[(w*t*cos(a+.11*sin(5*t)),w*t*sin(a+.11*sin(5*t)),radius*(1.598-3.12*t+.418*sin(5.189*t))) for t in circle(.063,1,6)]
        taper(s,"bole"+str(trunk_key),pts,.42*radius,.078*radius,7)
    return sway,lean,zmax

def broadleaf(seed,palette,fork,thick,lean=1,distant=False):
    s=skin()
    r=[seed]
    zmax=sample(r,12.339,15.156)
    st=split_trunk(s,r,zmax,thick,sample(r,-1.271,1.88)*lean,
                   sample(r,-.862,1.577)*lean,1 if seed%3 else 5)
    start=sample(r,0,tau)
    spread=sample(r,.912,1.297)
    count=15 if distant else 19
    for i in range(count):
        v=(i+.37)/count
        t=fork+(.976-fork)*v
        a=start+i*2.39996+sample(r,-.56,.56)
        d=(.804+.362*sin(v*4.717-.516))
        l=sample(r,1.877,3.969)*spread*d
        h=sample(r,1.118,3.859)*(1.25-v*.646)
        x,y,z=trunk_offset(st,t)
        sweep=sample(r,-.6,.72)
        path=[]
        for j in range(7):
            k=j/6
            w=a+k*sweep+sample(r,-.049,.049)
            u=k*l+sample(r,-.063,.045)*k
            path.append((x+cos(w)*u,y+sin(w)*u,z+h*k+sin(k*6.237)*l*.057+sample(r,-.076,.08)*k))
        taper(s,"bole1",path,(1.22-v*.732)*thick*.397,.017,8)
        # Bifurcations at different distances from the trunk. Groups of
        # leaves grow off the twigs, with openings into the crown.
        for j in range(7):
            k=2+min(4,int(.697*j))
            p=path[k]
            w=a+sample(r,.38,1.641)*(-1 if j%2 else 1)
            if j==6: w=a+sweep
            u=sample(r,.51,1.277)*(1.26-.33*v)*spread
            v1=sample(r,-.202,1.237)+v*.364
            q=(p[0]+cos(w)*u,p[1]+sin(w)*u,p[2]+v1)
            mid=(p[0]+cos(w-.21)*u*.473,p[1]+sin(w-.21)*u*.473,p[2]+v1*.531-.134)
            taper(s,"bole1",[p,mid,q],.023,.009,6)
            stalks(s,mid,q,w,r,palette,1.242 if distant else 1.157,1.577 if distant else 1.37)
            if not distant or j%3==2:
                stalks(s,p,mid,w+.41,r,palette,.947,1.136)
    return s

def plant_copies(s,parent,tag,entries):
    obj=None
    for p in entries:
        x,y,az,w,h=p[:5]
        z=p[5] if len(p)>5 else ground(x,y)
        if obj is None:
            obj=finish(s,tag,parent,(x,y,z),az)
            obj.scale=(w,w,h)
        else:
            repeat(obj,parent,(x,y,z),az,(w,w,h))

def hemlock(seed):
    # Pendant sprays with a relatively open centre. Flat, offset tiers fan
    # out from the twigs to carry the silhouette in the distance.
    s=skin()
    r=[seed]
    stem=split_trunk(s,r,10.824,.171,.257,-.244,1)
    for j in range(72):
        u=(j+.591)/72
        az=2.401*j+sample(r,-.373,.37)
        p=trunk_offset(stem,.16+.828*u)
        l=(.408+2.347*(1-u)**.68)*sample(r,.734,1.288)
        lift=.256+u*.587
        def pt(f):
            a=az+sin(j+f*4.421)*.079
            return (p[0]+f*l*cos(a),p[1]+f*l*sin(a),p[2]+lift*f-.173*l*sin(pi*f))
        taper(s,"bole1",[pt(t) for t in circle(0,1,7)],.043-.025*u,.008,6)
        for i in range(12):
            v=.19+i*.067
            q=pt(v)
            side=1 if i%2 else -1
            b=az+side*sample(r,.388,1.269)
            d=l*sample(r,.197,.339)*(1.335-v*.676)
            h=sample(r,-.19,.353)
            end=(q[0]+d*cos(b),q[1]+d*sin(b),q[2]+h)
            taper(s,"woods30",[q,end],.018,.003,4)
            for k in range(9):
                f=k/9
                a=tuple(mix(q[idx],end[idx],f) for idx in range(3))
                w=b+(-1 if k%2 else 1)*sample(r,.454,1.346)
                size=sample(r,.134,.269)*(1.13-v*.337)
                hue=min(4,int(sample(r,0,2.879)+f*1.602))
                twig_leaf(s,a,w,size*.228,size,sample(r,-.131,.152),
                          "woods"+str(30+hue),sample(r,-.885,1.551))
    return s

def laurel(seed,palette=5,blossoms=False):
    s=skin()
    r=[seed]
    for j in range(14):
        az=sample(r,0,.373)+j*2.38
        length=sample(r,.411,1.469)
        d=sample(r,.197,.987)
        x=cos(az)*d
        y=sin(az)*d
        from0=(x*.085,y*.085,-.47)
        q=(x*.476+.068,y*.431-.044,length*.429)
        v=(x,y,length*(1.28-d*.691))
        taper(s,"bole0",[from0,(x*.141,y*.128,.029),q,v],.031,.012,6)
        for i in range(4):
            a=az+i*2.497+sample(r,-.606,.53)
            reach=sample(r,.141,.366)
            t=.174+i*.266
            tail=tuple(mix(q[f],v[f],t) for f in range(3))
            l=(tail[0]+cos(a)*reach,tail[1]+sin(a)*reach,tail[2]+sample(r,.148,.392))
            joint=(mix(tail[0],l[0],.712),mix(tail[1],l[1],.712),mix(tail[2],l[2],.484))
            taper(s,"stalk",[tail,joint,l],.0091,.0027,5)
            for k in range(11):
                base0=tuple(mix(l[f],joint[f],k*.071) for f in range(3))
                ang=a+k*2.4021
                hue=int(min(4,sample(r,0,2.64)+(10-k)*.149))
                w=sample(r,.019,.049)
                branch_leaf(s,base0,ang,sample(r,-.85,.93),w,sample(r,.129,.281),
                            "woods"+str(5*palette+hue),sample(r,-.21,.453)-.052*k)
            if blossoms and sample(r)<.043:
                for k in range(8):
                    t=sample(r,0,tau)
                    flowers(s,l[0]+.035*sin(t),l[1]+.035*cos(t),l[2]+.049,r,
                            "lavender" if i%2 else "petal",sample(r,.574,.777),5)
    return s

# Assembly: main_level
def main_level(root):
    # An upturned concrete tray with real openings for the hatch, kitchen
    # steps and stairwell. There is no surface over the water stair.
    floor=[
        (LEFT+.157,FRONT+.157,RIGHT-.157,HATCH_S),
        (-5.672,HATCH_S,HATCH_W,HATCH_N),
        (HATCH_E,HATCH_S,RIGHT-.157,.815),
        (LEFT+.157,HATCH_S,-5.672,-3.201),
        (-5.672,HATCH_N,HATCH_E,.815),
        (-5.672,.815,6.077,5.913),
        (6.077,.815,7.931,2.48),
        (-9.045,3.753,-5.672,8.371),
        (-12.571,6.261,-9.045,8.669),
        (-8.165,8.371,-4.816,8.816),
        (-5.672,5.913,-1.444,7.249)]
    s=skin()
    for x,y,u,v in floor:
        if x==HATCH_E and y==HATCH_S:
            bedface(s,[(x,y,u,HATCH_N)],A,.187)
            bedface(s,[(x,HATCH_N,u,v)],A,.534)
        else:
            bedface(s,[(x,y,u,v)],A,.534)
    # The upper outside corners turn in at the east loggia and west hearth.
    bent_edge(s,[(-5.704,-3.149),(LEFT+.111,-3.149),(LEFT+.111,FRONT+.111),
                 (RIGHT-.111,FRONT+.111),(RIGHT-.111,.86),(7.643,.86)],
              A_BEAM,A_RIM,.222)
    slab(s,"tray",-12.629,6.069,-9.166,6.307,A-.52,A+.384)
    slab(s,"tray",-12.629,6.253,-12.41,8.498,A-.516,A+.368)
    for x in (-4.768,2.134,8.826):
        # Drips and outlets beneath the bullnose.
        rod(s,"tarnish",(x,FRONT+.035,A-.446),(x,FRONT-.083,A-.446),.029,24)
        rod(s,"recess",(x,FRONT-.084,A-.446),(x,FRONT-.086,A-.446),.022,21)
    finish(s,"main-tray",root,display_layer="main")
    s=skin()
    pavepack(s,floor,A,891,.661)
    finish(s,"living-flags",root,display_layer="main")

# Assembly: foundations
def foundations(root):
    # The outside foundations are in battered local stone. The centre
    # beams project nearly fifteen feet. Their haunches slope into the rock.
    s=skin()
    wallpack(s,[(-5.744,-2.189,-5.18,1.781),(-1.792,-2.88,-1.243,5.674),
                (1.87,-2.88,2.423,5.674),(5.556,-2.88,6.074,4.475)],
             STREAM-.778,STREAM+.414,187,1.11,True)
    wallpack(s,[(-5.745,-1.786,-5.185,1.782),(-5.238,1.179,-4.765,3.29),
                (4.776,3.015,5.648,5.674)],
             STREAM+.403,A_BEAM+.014,549,1.,True)
    wallpack(s,[(-5.733,5.568,6.113,6.179),(-8.841,3.725,-5.669,4.178),
                (-9.019,4.12,-8.437,8.244),(-8.52,8.115,-4.282,8.582)],
             STREAM-.45,A_BEAM+.009,612,1.26,True)
    wallpack(s,[(-6.278,-3.056,-5.558,.774),(-5.583,-3.11,-4.874,-2.746),
                (-5.734,-.3,-4.792,3.517)],STREAM-.586,A-.357,854,1.16,True)
    finish(s,"creek-piers",root,display_layer="plinth")
    s=skin()
    for k,(x,wd) in enumerate(((-5.425,.652),(-1.525,.86),(2.133,.86),(5.819,.715))):
        # The easternmost cantilever peters out at the suspended stairs.
        far=-3.187 if k==3 else -4.386
        p=[(-2.535,STREAM+.393),(1.133,STREAM+.393),(5.665,STREAM+1.24),
           (5.665,A_BEAM+.018),(far,A_BEAM+.018)]
        a=.181
        def outline(poly,u): return [(x+u*d,y,z) for y,z,d in poly]
        wedge=[(y,z,a if j<3 else wd/2) for j,(y,z) in enumerate(p)]
        loft(s,"undercoat",[outline(wedge,-1),outline(wedge,1)],smooth=False,caps=True)
        rect(s,"ledge",x-wd*.5,far,A_BEAM-.052,x+wd*.5,5.648,A_BEAM+.029,.018)
        rect(s,"wet-wall",x-.206,-2.573,STREAM+.38,x+.206,.979,STREAM+.512,.023)
    finish(s,"cantilever-haunches",root,display_layer="plinth")

# Assembly: bedroom_terraces
def bedroom_terraces(root):
    s=skin()
    # Remain independent of the concrete trellis over the water stair.
    areas=[
        (MASTER_W+.114,MASTER+.144,MASTER_E-.112,-1.097),
        (-5.649,-1.097,6.191,2.424),
        (6.191,-1.097,7.346,-1.005),
        (6.191,1.955,7.346,2.424),
        (7.346,-1.097,14.477,2.424),
        (-5.649,2.424,6.036,4.012),
        (-9.022,4.012,6.036,4.783),
        (-9.022,4.783,1.482,5.981),
        (4.874,4.783,6.036,5.981),
        (-9.022,5.981,6.036,6.372),
        (-9.022,6.372,3.334,6.969),(-4.864,6.969,3.334,7.492),
        (-4.771,7.492,-.981,8.661),
        (-9.022,6.969,-4.771,8.684)]
    # The cross lattice at the centre of the living room sits in a recess,
    # above the finished soffit. Leave the structural skin above it intact.
    for x,y,u,v in areas:
        a,b=max(x,-3.664),max(y,-1.576)
        c,d=min(u,.338),min(v,2.426)
        if c<=a or d<=b:
            bedface(s,[(x,y,u,v)],B,B-B_BEAM)
            continue
        for i,j,k,l in ((x,y,u,b),(x,d,u,v),(x,b,a,d),(c,b,u,d)):
            if k-i>.001 and l-j>.001: bedface(s,[(i,j,k,l)],B,B-B_BEAM)
        bedface(s,[(a,b,c,d)],B,B-A-2.536)
    bent_edge(s,[(MASTER_W+.1,.796),(MASTER_W+.1,MASTER+.101),
                 (MASTER_E-.1,MASTER+.101),(MASTER_E-.1,-1.24),
                 (14.501,-1.24),(14.501,2.466)],B_BEAM,B_RIM,.204)
    # Recessed stair in east bedroom terrace.
    sill(s,7.277,-1.025,7.473,2.155,B_BEAM,B+.692)
    sill(s,6.101,-1.112,7.438,-.933,B_BEAM,B+.692)
    # The west dressing room terrace sits higher and runs into the rock.
    terrace(s,[(-17.535,4.553,-9.184,4.786),
               (-17.535,4.748,-17.302,9.543),
               (-17.357,9.319,-14.556,9.543),
               (-14.769,9.318,-14.554,10.774),(-14.697,10.55,-10.894,10.775)],WEST-.702,WEST+.791)
    slab(s,"tray",-17.424,4.677,-10.914,9.466,WEST-.701,WEST-.056,.017)
    slab(s,"tray",-10.931,6.297,-9.135,9.466,WEST-.701,WEST-.056,.017)
    for j in range(2):
        t=-10.934+j*.226
        slab(s,"tray",t,4.72,t+.234,6.309,WEST-.691,WEST-.178*j,.013)
    slab(s,"tray",-10.801,4.675,-9.094,6.307,WEST-.711,B-.049,.014)
    # Lip into the upper drive, cut back around the dressing stair.
    slab(s,"tray",-14.731,9.458,-9.199,10.763,WEST-.7,WEST-.046,.016)
    slab(s,"tray",-11.01,10.552,-8.21,10.759,WEST-.684,WEST+.457,.022)
    slab(s,"tray",-9.294,8.887,-9.087,10.658,WEST-.704,WEST+.446,.021)
    slab(s,"tray",-11.341,8.997,-11.133,10.662,WEST-.671,WEST+.765,.04)
    slab(s,"tray",-9.273,5.125,-8.989,6.296,WEST-.677,WEST-.036,.019)
    # Water outlets on the narrow edge of the projecting tray.
    for side in (-1,1):
        x=MASTER_W if side<0 else MASTER_E
        for y in (-7.529,-6.336,-5.143,-3.95,-2.757):
            rod(s,"rack",(x-side*.022,y,B-.144),(x+side*.092,y,B-.164),.028,16)
            rod(s,"putty",(x+side*.093,y,B-.164),(x+side*.094,y,B-.164),.021,16)
    finish(s,"bedroom-tray",root,display_layer="second")
    s=skin()
    pavepack(s,areas,B,4171,.607,1.081)
    paving(s,-17.414,4.769,-10.914,9.345,WEST,3971,.628)
    paving(s,-10.917,6.296,-9.126,9.344,WEST,532,.512)
    paving(s,-14.578,9.333,-9.159,10.711,WEST,7017,.558)
    paving(s,-10.45,4.781,-9.093,6.305,B+.009,231,.516)
    finish(s,"upper-flags",root,display_layer="second")

# Assembly: trellis
def trellis(root):
    # Eight slots in the grating visible looking up from the stream.
    s=skin()
    y0=MASTER-.122
    shadeband(s,(MASTER_E-.077,y0,MASTER_E+.333,-1.123),B_FASCIA,.211,"sw")
    shadeband(s,(TRELLIS-.279,y0,TRELLIS,-1.254),B_FASCIA,.211,"se")
    for j in range(9):
        y=y0+.128+j*((-1.194-y0-.277)/8)
        a=MASTER_E+.325
        b=TRELLIS-.274
        slab(s,"tray",a,y-.135,b,y+.135,B_BEAM,B_FASCIA,.016,.027)
        if j==0: roll(s,a,y-.132,b,y-.132,B_BEAM+.103,.102)
        for p in (a+.035,b-.035):
            rect(s,"rack",p-.009,y-.128,B_BEAM-.003,p+.009,y+.128,B_BEAM+.005)
        # Pentagonal reflector plates on the side of each joist.
        for pair in range(4):
            for xx in (a+.207+pair*.81,a+.504+pair*.81):
                leaf_shield(s,xx,y-.136,B_BEAM+.116,.077)
    # Slim overhang wraps west along the window wall.
    shadeband(s,(-6.399,FRONT-.359,MASTER_W+.025,1.013),B_FASCIA,.207,"sw")
    # The south drip returns at the edge of the stair slot.
    shadeband(s,(TRELLIS-.006,-1.274,7.547,-1.07),B_FASCIA,.205,"s")
    rect(s,"roof-lap",-6.312,FRONT-.329,B_FASCIA-.002,MASTER_W-.008,.995,B_FASCIA+.008)
    finish(s,"river-trellis",root,display_layer="second")
    s=skin()
    for i in range(3):
        x=-15.123+i*1.176
        shadeband(s,(x,9.466,x+.196,11.102),B_FASCIA,.181,"n")
    finish(s,"kitchen-fins",root,display_layer="second")

# Assembly: gallery_tray
def gallery_tray(root):
    s=skin()
    # Third level, with the stair well, gallery lantern and rooms on either side.
    areas=[(-4.553,1.011,1.215,4.161),(1.215,1.011,3.212,1.952),
           (3.212,1.011,5.803,4.161),(-5.315,4.161,5.803,4.806),
           (-8.816,4.806,5.803,6.544),(-8.816,2.983,-5.315,4.806),
           (-8.816,6.544,-1.704,8.897),(1.759,6.544,3.22,7.912),
           (-1.704,7.51,1.759,7.912),(-1.705,7.912,.026,8.891)]
    # The lantern remains a real opening through to the level below.
    bedface(s,areas,C,C-C_BEAM)
    terrace(s,[(-4.759,.806,6.007,1.028),(5.788,1.002,6.007,6.659),
               (4.219,6.411,5.916,6.659)],C_BEAM,C_RIM)
    for x in (-4.12,-.908,2.316,5.528):
        rod(s,"tarnish",(x,.83,C+.059),(x,.725,C+.017),.027,24)
        rod(s,"recess",(x,.722,C+.016),(x,.719,C+.015),.022,24)
    finish(s,"gallery-tray",root,display_layer="third")
    s=skin()
    pavepack(s,areas,C,2462,.532)
    finish(s,"gallery-flags",root,display_layer="third")
    s=skin()
    # The long thin canopy crosses the whole south front. Keep the roof
    # membrane back from the radiused lip on the three exposed sides.
    shadeband(s,(-7.837,GALLERY,16.321,1.024),C_BEAM+.208,.208,"sew")
    shadeband(s,(5.964,1.012,7.851,5.027),C_BEAM+.206,.206,"n")
    shadeband(s,(7.842,1.012,16.319,2.68),C_BEAM+.207,.207,"en")
    shadeband(s,(-7.839,1.013,-5.228,3.201),C_BEAM+.206,.206,"w")
    slab(s,"ballast",-7.769,GALLERY+.074,16.239,.818,C_BEAM+.206,C_BEAM+.228,.005)
    slab(s,"ballast",6.001,.812,7.821,4.926,C_BEAM+.204,C_BEAM+.227,.004)
    slab(s,"ballast",7.798,.813,16.238,2.53,C_BEAM+.204,C_BEAM+.226,.004)
    finish(s,"south-blade",root,display_layer="third")

# Assembly: main_chimney
def main_chimney(root):
    # The open joint at the glazing is important: neither chimney has
    # a flat return where the steel meets rough stone.
    s=skin()
    wallpack(s,[(FLUE_X,.668,-5.296,3.763),(-5.3,.681,-4.853,1.716),
                (-5.294,2.919,-4.564,3.769)],A-.018,A+1.188,762)
    wallpack(s,[(-4.882,.681,-4.565,.866),(-4.878,1.491,-4.563,1.716)],A-.012,A+1.199,1389)
    ledgestone(s,-4.899,.802,-4.56,1.517,A-.01,A+.404,5371)
    # The hearth and its backing are separate, leaving the fire recess open.
    ledgestone(s,FLUE_X,.675,FLUE_E,3.764,A+1.183,B,1754)
    ledgestone(s,-9.23,3.598,-8.469,7.42,A-.013,B,1811)
    ledgestone(s,-9.23,8.362,-8.469,8.655,A-.013,B,1817)
    ledgestone(s,-9.23,7.369,-8.469,8.489,A+2.011,B,1820)
    ledgestone(s,-4.633,5.447,-4.448,6.41,A-.008,B_BEAM+.001,1827)
    wallpack(s,[(-8.542,3.616,-8.168,4.015),(-5.21,6.32,-4.598,7.352),
                (-7.188,8.529,-4.642,9.081),(-5.065,7.076,-4.602,8.633)],A-.014,B_BEAM,1871)
    # The small secondary window separates the living room hearth and kitchen.
    wallpack(s,[(-5.094,4.821,-4.594,5.546)],A-.098,B_BEAM+.03,1881)
    finish(s,"hearth-stone",root,display_layer="main")
    s=skin()
    ledgestone(s,FLUE_X,.668,FLUE_E,3.814,B+.989,C+.009,7292)
    wallpack(s,[(FLUE_X,.671,FLUE_E,1.614),(FLUE_X,2.751,FLUE_E,3.814),
                (FLUE_X,1.594,-5.145,2.77)],B-.005,B+.992,7293)
    wallpack(s,[(-5.177,3.808,-4.576,4.475),
                (-9.228,3.691,-8.472,5.32),(-9.219,6.677,-8.492,8.984),
                (-8.492,3.637,-8.173,4.024),(-6.718,8.55,-4.613,9.035)],
             B-.014,C+.029,2138)
    finish(s,"dressing-wall",root,display_layer="second")
    s=skin()
    ledgestone(s,FLUE_X,.669,FLUE_E,3.782,C,ROOF+.023,2961)
    wallpack(s,[(-5.051,3.804,-4.55,4.511),(-5.049,5.186,-4.542,8.914),
                (-9.213,3.718,-8.453,5.279),(-8.514,3.714,-8.132,4.087),
                (-9.214,7.209,-8.508,9.014),(-8.619,8.556,-4.78,9.046)],
             C,ROOF+.027,2986)
    ledgestone(s,-9.374,5.925,-8.514,6.789,B+.003,ROOF+.764,3283)
    ledgestone(s,-9.199,6.732,-8.561,7.258,C+1.712,ROOF+.132,3286)
    finish(s,"library-stone",root,display_layer="third")
    s=skin()
    ledgestone(s,FLUE_X,.666,FLUE_E,5.324,ROOF-.015,CHIMNEY,8138,"sew")
    ledgestone(s,-5.047,5.315,-4.535,9.061,ROOF-.016,CHIMNEY,8144,"enw")
    ledgestone(s,FLUE_X,5.235,-5.044,5.348,ROOF-.016,CHIMNEY,8246,"n")
    ledgestone(s,-9.225,3.704,-8.248,5.948,ROOF-.021,ROOF+.771,3650)
    for j in range(3):
        y=1.844+1.175*j
        rect(s,"mortar",-5.657,y-.408,CHIMNEY-.022,-4.672,y+.409,CHIMNEY+.113,.016)
        for y0 in (y-.261,y+.261):
            for x in (-5.43,-4.884):
                rect(s,"deep",x-.043,y0-.041,CHIMNEY+.099,x+.041,y0+.041,CHIMNEY+.211,.007)
        rect(s,"roof-lap",-5.616,y-.385,CHIMNEY+.199,-4.69,y+.386,CHIMNEY+.237,.014)
    finish(s,"chimney-caps",root,display_layer="roof")

# Assembly: main_walls
def main_walls(root):
    s=skin()
    wallpack(s,[(-5.743,-3.516,-4.875,-2.774),(1.677,-3.508,2.656,-2.781),
                (5.17,-.938,6.162,.191),(5.753,.183,6.18,3.581),
                (4.791,2.989,5.857,3.578),(1.683,2.943,2.138,4.827),
                (2.124,2.941,2.8,3.413)],A-.014,B_BEAM+.014,27)
    ledgestone(s,-4.688,7.075,-1.279,7.474,A-.014,A+1.46,1377)
    wallpack(s,[(-1.643,6.053,-1.257,7.481),
                (-1.582,5.826,-.654,6.443),(1.699,5.826,4.552,6.443),(4.945,6.037,6.173,6.459),
                (5.817,5.159,6.168,6.253),(4.762,4.878,5.984,5.301),
                (6.91,4.599,9.711,5.19)],A-.01,B_BEAM+.029,316)
    ledgestone(s,-.69,5.895,1.724,6.419,A-.017,B_BEAM+.025,1967,"sen")
    finish(s,"main-piers",root,display_layer="main")
    s=skin()
    # The long east entry wall extends to the end of the plunge pool.
    wallpack(s,[(7.912,2.221,15.105,2.737),(14.244,1.919,15.137,2.554)],
             A-.004,B_BEAM+.017,42)
    ledgestone(s,-12.623,7.283,-12.13,8.232,A+.356,B_BEAM+.008,833)
    finish(s,"loggia-pier",root,display_layer="main")
    s=skin()
    wallpack(s,[(-1.338,5.959,1.061,6.476),(-4.753,5.417,-4.431,5.898),
                (3.278,5.983,4.766,6.422),(5.66,-.583,6.178,.055),
                (5.659,.465,6.164,2.476),(5.66,2.872,6.173,3.629),
                (5.778,4.888,6.177,5.864),(6.03,4.586,9.676,5.117),
                (7.911,2.231,15.139,2.747),(14.253,1.922,15.139,2.741)],B_BEAM+.01,C_BEAM+.027,42)
    finish(s,"guest-balcony-stone",root,display_layer="second")
    s=skin()
    ledgestone(s,7.922,2.233,15.144,2.748,C_BEAM-.004,C_BEAM+.66,1892)
    ledgestone(s,14.34,1.92,15.144,2.714,C_BEAM-.007,C_RIM+.054,389)
    wallpack(s,[(3.02,6.032,4.785,7.016),(-.435,6.037,1.233,6.548)],C-.009,ROOF-.128,1785)
    finish(s,"upper-stone",root,display_layer="third")

# Assembly: curtain_wall
def curtain_wall(root):
    paint("creek-glass","52706a",.35,.119,.205)
    paint("smoked","344a46",.413,.173,.344)
    paint("celadon","879b88",.084,.354,.778)
    s=skin()
    # Four reinforced Ts interrupt the shallower intermediate bars.
    sx0=-4.561
    sx1=1.476
    h=A_RIM+.055
    y=FRONT+.264
    steel_window(s,(sx0,y,sx1,y),h,B_BEAM-.024,8)
    for x in (sx0,sx0+(sx1-sx0)*.25,sx1-(sx1-sx0)*.25,sx1):
        rect(s,"rust",x-.034,y-.041,A-.015,x+.034,y+.053,B_BEAM,.0045)
        for side in (-1,1):
            a=x+side*.034
            rect(s,"red",a-.00476,y-.039,A+.028,a+.00476,y+.038,B_BEAM-.008,.0018)
        rect(s,"edge",x-.068,y-.047,A+.017,x+.068,y-.033,B_BEAM,.0021)
        rect(s,"walnut",x-.058,y+.069,A+.108,x+.058,y+.097,h-.011,.003)
    for x0,x1 in ((-5.197,sx0),(sx1,2.219)):
        steel_window(s,(x0,y,x1,y),h,B_BEAM-.024,1,(.357,.781))
    for x,a,b,n in ((-5.117,-3.442,y,5),(2.166,y,-5.541,3)):
        steel_window(s,(x,a,x,b),A+.028,B_BEAM-.022,n,(),(0,1,3,4))
        rect(s,"tray",x-.122,y-.089,A-.004,x+.134,y+.19,A_RIM+.016,.032)
        for j in range(5):
            py=a+(b-a)*j/4
            rect(s,"brass-trim",x-.046,py-.066,A-.003,x+.046,py+.063,A+.005)
    finish(s,"river-window",root,display_layer="main")
    s=skin()
    # The natural stone return and cantilevered walnut shelves cross the
    # low horizontal panes on the west side.
    slab(s,"tray",-6.289,-3.079,-5.136,.97,A-.368,A+.799,.038)
    steel_window(s,(-5.772,.702,-5.772,-2.802),A+.829,B_BEAM-.02,(.623,2.826),(.776,1.023))
    timber(s,"walnut",-5.844,-2.898,A+.804,-5.152,.753,A+.858,2)
    for x in (-5.779,-5.364,-5.206):
        rect(s,"walnut",x-.083,-2.914,A+.798,x+.083,.775,A+.859,.005)
    # Fold at the hatch corner, above the L-shaped stone support.
    steel_window(s,(2.166,-5.541,2.303,-5.541),A+.915,B_BEAM-.025,1,(.515,1.011))
    # Dining room, glass hatch and the small easterly wing.
    sill(s,HATCH_W-.095,HATCH_N-.009,5.787,HATCH_N+.18,A-.018,A+.871)
    cy_s=HATCH_S-.013
    steel_window(s,(5.82,cy_s,5.82,HATCH_N+.128),A+.915,B_BEAM-.023,(.539,),(.439,.986))
    steel_window(s,(HATCH_W-.066,cy_s,5.82,cy_s),A+.915,B_BEAM-.025,(1.989,2.978),(.515,1.011))
    # The upper hatch sits between the living room and exterior terrace.
    # At its north the opening is directly adjacent to the main room.
    steel_window(s,(5.827,HATCH_N+.111,5.827,-.875),A+.029,B_BEAM-.025,3,(),(0,1,2))
    steel_window(s,(-1.477,7.209,-4.621,7.209),A+1.468,B_BEAM-.015,(.384,2.307),(.207,.381,.565),(),True)
    steel_window(s,(-5.016,4.838,-5.016,3.748),A+.018,B_BEAM-.027,1,(),(0,))
    # Slender side lights above the kitchen door.
    rect(s,"walnut",-4.708,3.71,A-.016,-4.637,3.817,B_BEAM,.006)
    rect(s,"walnut",-4.691,4.765,A-.011,-4.619,4.857,B_BEAM,.006)
    # Kitchen and the later servants' sitting room.
    steel_window(s,(-8.38,3.776,-6.926,3.776),A+.033,B_BEAM-.021,2,(.487,1.726),(0,1))
    for line,n in [((-6.926,3.776,-5.584,3.776),2),((-9.045,8.645,-9.045,6.096),3),
                   ((-9.015,8.596,-12.534,8.596),4)]:
        steel_window(s,line,A+.728,B_BEAM-.03,n,(.449,.884),(),True)
        beam(s,"tray",(line[0],line[1],A+.332),(line[2],line[3],A+.332),.193,.746)
    finish(s,"corner-glazing",root,display_layer="main")

# Assembly: upper_sashes
def upper_sashes(root):
    s=skin()
    # Coursed corner sash. The folded return seats on slim steel angles.
    for j,(lo,hi,layer) in enumerate(((A+.117,B,"main"),(B,C,"second"),(C,ROOF-.182,"third"))):
        s=skin()
        riseglass(s,-8.471,3.925,-7.842,3.925,lo,hi,1,.35)
        if j==1:
            steel_window(s,(-7.842,3.925,-7.842,2.986),lo,C_BEAM,1)
            riseglass(s,-7.842,2.986,-7.324,2.986,lo,C_BEAM,1,.349)
            riseglass(s,-7.324,2.986,-5.728,2.986,lo,C_BEAM,1,.349)
        else:
            riseglass(s,-7.842,3.925,-7.842,2.986,lo,hi,1,.35)
            riseglass(s,-7.842,2.986,-5.728,2.986,lo,hi,3,.35)
        # Narrow outer vertical cover straps and joint at the fold.
        rect(s,"edge",-7.886,2.937,lo,-7.828,2.989,hi,.006)
        finish(s,"tower-windows-"+str(j+1),root,display_layer=layer)
    s=skin()
    # Paired doors between the main bedroom and the cantilevered terrace.
    steel_window(s,(-4.534,-.632,-3.038,-.632),B+.024,C_BEAM-.019,2,(),(1,))
    steel_window(s,(-1.542,-.632,-.794,-.632),B+.024,C_BEAM-.019,1,(),(0,))
    # A pair of outward-opening leaves, as seen in the terrace view.
    steel_window(s,(-3.041,-.683,-2.769,-1.351),B+.051,C_BEAM-.059,1,(),(0,))
    steel_window(s,(-1.525,-.681,-1.624,-1.399),B+.051,C_BEAM-.059,1,(),(0,))
    rect(s,"red",-3.058,-.676,B,-1.533,-.586,B+.031,.003)
    rect(s,"red",-3.058,-.676,C_BEAM-.057,-1.533,-.586,C_BEAM,.004)
    for k in (0,1,2):
        h=B+.154+k*.881
        for x in (-1.526,-3.041):
            drum(s,"tarnish",.019,h-.058,h+.061,19,(x,-.676,0),.002)
    steel_window(s,(-.794,-.632,2.205,-.632),B+.837,C_BEAM-.017,3,(.559,))
    slab(s,"tray",-.836,-.743,2.241,-.515,B-.011,B+.813,.022)
    steel_window(s,(-4.551,.769,-4.551,-.637),B+.814,C_BEAM-.018,2,(.406,.805))
    slab(s,"tray",-4.707,-.688,-4.444,.85,B-.008,B+.793)
    slab(s,"tray",-5.184,-.704,-4.545,-.54,B-.009,B+.713,.016)
    riseglass(s,-5.184,-.63,-4.513,-.63,B+.741,C_BEAM-.019,1,.399)
    # The bedroom bathroom steps back from the guest suite.
    steel_window(s,(2.209,-1.153,5.688,-1.153),B+.72,C_BEAM-.021,4,(.424,.839),(),True)
    slab(s,"tray",2.172,-1.254,5.726,-1.073,B-.014,B+.703,.027)
    steel_window(s,(5.91,.046,5.91,.538),B+.043,C_BEAM-.026,1,(.821,1.236,1.65))
    steel_window(s,(5.934,2.389,5.934,3.031),B+.593,C_BEAM-.026,1,(.482,.952))
    # West bedroom, loggia return and dressing-room stair windows.
    steel_window(s,(-8.935,5.966,-8.935,5.297),WEST+.031,C_BEAM-.015,1,(),(0,))
    steel_window(s,(-4.788,8.754,-8.743,8.754),B+.684,C_BEAM-.014,5,(.457,.914),(),True)
    slab(s,"tray",-8.936,8.618,-4.724,8.884,B-.013,B+.657)
    # From the upper end of the bridge the open corner reads as a pair
    # of white reveals around four rows of continuous Cherokee-red lights.
    slab(s,"tray",4.737,6.22,6.163,6.549,B_BEAM+.006,B+.371,.017)
    slab(s,"tray",5.838,5.747,6.179,6.517,B_BEAM+.007,B+.373,.013)
    steel_window(s,(6.083,6.492,4.738,6.492),B+.387,C_BEAM-.01,3,
                 (.429,.857,1.277),(0,),True)
    steel_window(s,(6.084,5.786,6.084,6.494),B+.389,C_BEAM-.011,2,
                 (.428,.855,1.276),(0,),True)
    shadeband(s,(4.314,6.349,6.274,6.818),C_BEAM+.163,.163,"en")
    steel_window(s,(6.039,3.593,6.039,4.923),B+.024,C_BEAM-.012,(.569,),(),(1,))
    finish(s,"bedroom-sashes",root,display_layer="second")
    s=skin()
    steel_window(s,(-4.6,4.623,3.311,4.623),C+.031,ROOF-.226,10,(),(1,2,5,6,8,9))
    riseglass(s,3.309,4.616,3.309,6.068,C+.65,ROOF-.229,1,.451)
    slab(s,"cream",3.195,4.594,3.451,6.12,C-.036,C+.632,.02)
    riseglass(s,1.857,7.773,.437,7.773,C+.819,ROOF-.225,2)
    steel_window(s,(3.087,7.773,1.856,7.773),C+.027,ROOF-.225,1,(),(0,))
    steel_window(s,(-8.832,5.998,-8.832,5.213),C+.03,ROOF-.226,1,(),(0,))
    steel_window(s,(-8.962,7.321,-8.962,6.724),C+.044,C+1.719,1)
    finish(s,"library-sashes",root,display_layer="third")

# Assembly: roofscape
def roofscape(root):
    s=skin()
    # The narrow roof of the gallery has a continuous central lantern.
    for area,edges in [
        ((-8.864,2.598,-5.266,5.022),"s"),
        ((-8.71,4.961,-4.568,8.8),""),
        ((-4.614,4.534,3.455,5.763),"se"),
        ((-4.602,6.459,3.45,7.917),"en"),
        ((-4.581,5.759,-4.052,6.465),""),
        ((3.04,5.731,3.45,6.463),"e"),
        ((-4.668,7.912,.046,9.101),"ne"),
        ((2.985,6.482,5.005,7.898),"e")]:
        shadeband(s,area,ROOF,.219,edges)
        x,y,u,v=area
        rect(s,"ballast",x+.072,y+.072,ROOF-.004,u-.072,v-.072,ROOF+.019)
    for x,y,u,v in [(-8.878,8.443,-4.718,8.872),(-9.137,3.015,-8.925,8.845),
                    (-5.018,5.251,-4.783,9.027),(-4.75,8.86,.033,9.059)]:
        slab(s,"roofcap",x,y,u,v,ROOF-.019,ROOF+.104,.009)
    finish(s,"gallery-roof",root,display_layer="roof")
    s=skin()
    for x,y,u,v,z in [(-4.12,5.69,3.108,6.52,ROOF),(1.202,1.905,3.265,4.205,C)]:
        vertical=v-y>u-x
        for p,q,r,t in [(x,y,x+.069,v),(x+.054,y,u-.056,y+.069),
                        (u-.069,y,u,v),(x+.054,v-.069,u-.059,v)]:
            rect(s,"roof-lap",p,q,z-.124,r,t,z+.111,.004)
            rect(s,"edge",p-.008,q-.008,z+.093,r+.008,t+.008,z+.139,.006)
        n=3 if vertical else 12
        for i in range(n+1):
            xx=x+(u-x)*i/n
            rect(s,"red",xx-.019,y,z+.1,xx+.019,v,z+.139,.002)
            if i>0:
                solid(s,"celadon",[(a,b,z+.123) for a,b in ((xx-(u-x)/n,y+.042),(xx,y+.042),(xx,v-.035),(xx-(u-x)/n,v-.035))])
            for yy in (y+.061,v-.061):
                drum(s,"tarnish",.011,z+.137,z+.149,10,(xx,yy,0),.001)
        if vertical:
            for i in range(1,4):
                yy=y+(v-y)*i/4
                rect(s,"edge",x,yy-.019,z+.113,u,yy+.019,z+.143,.004)
        finish(s,"bedroom-lantern" if vertical else "gallery-lantern",root,display_layer="third" if vertical else "roof")
        s=skin()

# Assembly: drive_pergola
def drive_pergola(root):
    # The large east trellis spans the upper drive perpendicular to the
    # stream. Two joists spring around mature trunks using curved returns.
    s=skin()
    level=B_BEAM+.238
    for j,x in enumerate(RIB_X):
        a=7.817 if j<=3 else 5.282 if j<=6 else 3.281 if j>=8 else 5.149
        b=through(x,BROW)+.526
        if j in (5,9):
            tx,y=TREES[int(j==9)]
            sign=1 if j==5 else -1
            # These are quadrant turns, open against the collector,
            # leaving sufficient growth room around each trunk.
            radius=.498
            # Round joist continues tangent to the north leg at the elbow.
            # The inner pocket stays open where the trunk crosses the eave.
            turn_y=y+.043
            slab(s,"tray",x+sign*radius-.133,a-.096,x+sign*radius+.133,turn_y+.009,
                 level-.215,level-.001,.008,.014)
            start_angle=0 if sign>0 else pi/2
            path=[]
            for u in circle(start_angle,start_angle+pi/2,36):
                path.append([(x+cos(u)*r,turn_y+sin(u)*r,z) for r,z in (
                    (.37,level-.215),(.365,level-.208),(.365,level-.006),
                    (.371,level),(.625,level),(.631,level-.006),(.631,level-.209),
                    (.625,level-.215))])
            loft(s,"tray",path,caps=True)
            slab(s,"tray",x-.136,turn_y+.37,x+.137,b,level-.214,level,.008,.013)
        else:
            slab(s,"tray",x-.138,a-.047,x+.14,b,level-.213,level,.009,.024)
        for y in (a+.062,b-.134):
            rect(s,"rack",x-.108,y-.02,level-.22,x+.111,y+.022,level-.211,.001)
        if j==11:
            roll(s,x+.131,a-.244,x+.13,b,level-.106,.106)
    for x,y,u,v in [(3.002,7.527,6.254,7.958),(6.085,5.023,9.97,5.389),
                    (9.796,3.097,10.112,5.366),(9.895,2.758,14.06,3.329),
                    (6.039,5.321,6.279,7.561)]:
        slab(s,"tray",x,y,u,v,level-.221,level-.008,.012)
    for x,y,n in ((3.297,7.956,7),(6.566,5.382,7),(10.202,3.329,8)):
        for j in range(n):
            leaf_shield(s,x+.474*j,y+.007,level-.111,.084,pi)
    slab(s,"zinc",9.391,5.077,10.098,5.441,level-.013,level+.071,.007)
    for j in range(16):
        x=9.444+.039*j
        rect(s,"deep",x,5.108,level+.068,x+.024,5.407,level+.074)
    # Covered entrance patio, cupboard and the small wall opening.
    shadeband(s,(4.917,2.577,7.922,5.134),level,.22,"")
    shadeband(s,(7.916,2.611,9.985,5.168),level+.001,.22,"")
    shadeband(s,(3.021,5.917,6.118,7.634),level,.21,"")
    rect(s,"ballast",5.212,2.612,level-.008,9.827,4.985,level+.012)
    finish(s,"drive-trellis",root,display_layer="second")

# Assembly: water_stair
def water_stair(root):
    s=skin()
    # Steel hangers either side of the suspended treads. Plate-glass
    # panels upstairs slide back to a half-round stone seat at the hatch.
    n=15
    a=HATCH_W+.06
    stop=HATCH_E+.332
    run=(stop-a)/n
    rise=(A-LANDING)/n
    for j in range(1,n):
        z=A-j*rise
        x=a+(j-.46)*run
        slab(s,"ochre",x-run*.575,HATCH_S+.041,x+run*.575,HATCH_N-.053,z-.052,z,.012,.029)
        for y in (HATCH_S+.149,HATCH_N-.158):
            xx=x-.006
            rect(s,"rust",x-.105,y-.024,z-.087,x+.102,y+.024,z-.037,.004)
            rect(s,"red",xx-.021,y-.018,z-.092,xx+.021,y+.018,A-.015,.004)
            for k in (-1,1):
                drum(s,"tarnish",.017,z-.094,z-.087,12,(x+k*.083,y,0),.001)
    for y in (HATCH_S+.148,HATCH_N-.157):
        rect(s,"red",HATCH_W-.021,y-.052,A-.169,HATCH_E+.016,y+.052,A+.103,.008)
        rect(s,"edge",HATCH_W-.033,y-.077,A-.186,HATCH_E+.027,y+.077,A-.157,.003)
        for delta in (-.139,.108):
            x=stop+delta
            rect(s,"red",x-.033,y-.024,LANDING-.037,x+.033,y+.024,A+.01,.005)
            rect(s,"red",x-.034,y-.024,STREAM-.67,x+.034,y+.024,LANDING-.11,.004)
            for z in (LANDING+.039,A-.199):
                for k in (-1,1):
                    rod(s,"copper",(x,y+.024*k,z),(x,y+.029*k,z),.014,12)
    slab(s,"ochre",stop-.15,HATCH_S-.22,stop+1.244,HATCH_N+.175,LANDING-.114,LANDING,.025,.047)
    for y in (HATCH_S+.513,HATCH_N-.516):
        slab(s,"zinc",stop+.189,y-.257,stop+.461,y+.257,LANDING-.009,LANDING+.006,.004,.012)
        for i in range(27):
            rect(s,"recess",stop+.202,y-.237+i*.0182,LANDING+.005,stop+.45,y-.233+i*.0182,LANDING+.007)
    finish(s,"hanging-stair",root,display_layer="plinth")
    s=skin()
    # The return is one continuous curved plaster guard. The copper
    # track sits inside it. The hatch itself is a sliding glazed roof
    # with two folding end doors, not an open iron balustrade.
    cx=HATCH_E
    cy=(HATCH_N+HATCH_S)*.5
    g=A+.885
    for i,(r,z,w) in enumerate(((1.119,A+.093,.087),(1.124,g-.031,.168))):
        mat="groove" if i==0 else "tray"
        turn(s,mat,[(r-w,z),(r-w,A-.022),(r,A-.022),(r,z)],
             80,(cx,cy,0),(0,pi))
    for r in (1.009,1.071):
        ring(s,"tray",r,g-.036,.041,80,16,(cx,cy,0),(0,pi))
    turn(s,"tray",[(1.109,g-.028),(1.097,g-.007),(1.077,g),(1.008,g),(.981,g-.006),(.967,g-.034)],
         80,(cx,cy,0),(0,pi))
    turn(s,"recess",[(1.122,A-.03),(1.122,A+.064)],88,(cx,cy,0),(0,pi))
    slab(s,"tray",HATCH_W-.142,cy-1.122,cx+.014,cy-.957,A+.039,g,.042,.054)
    slab(s,"recess",HATCH_W-.114,cy-1.117,cx+.009,cy-.96,A-.035,A+.067,.009,.026)
    slab(s,"tray",cx-.217,cy+.952,cx+.018,cy+1.113,A-.009,g,.042,.055)
    # The warmed lower extension of the wall carries the guides for
    # the two sides of the opening. Four panels are shown closed.
    for y in (cy-.944,cy+.944):
        rect(s,"tray",HATCH_W-.023,y-.06,A-.22,cx+.318,y+.071,A+.606,.023)
        for j in range(4):
            h=A+.566+.026*j
            rect(s,"red",HATCH_W-.046,y-.059,h,cx-.004,y+.064,h+.026,.004)
            rect(s,"edge",HATCH_W-.054,y-.02,h+.023,cx+.03,y-.012,h+.03)
    fixed=s
    s=skin()
    for j in range(4):
        x=HATCH_W+.867+j*.849
        h=A+.584+j*.026
        for u in (x-.886,x):
            rect(s,"red",u-.018,cy-.939,h,u+.018,cy+.939,h+.034,.004)
            rect(s,"edge",u-.02,cy-.944,h+.031,u+.019,cy+.945,h+.036)
        for b in (-1,1):
            y=cy+b*.906
            rect(s,"putty",x-.88,y-.021,h+.002,x,y+.021,h+.026,.002)
        solid(s,"creek-glass",[(u,y,h+.017) for u,y in
              ((x-.874,cy-.9),(x,cy-.9),(x,cy+.9),(x-.874,cy+.9))])
    for side in (-1,1):
        y=cy+side*.836
        end=cy+side*.951
        for u in (end,y):
            rect(s,"rust",HATCH_W-.051,u-.022,A-.056,HATCH_W+.038,u+.022,A+.614,.004)
        for z in (A+.006,A+.578):
            rect(s,"rust",HATCH_W-.032,min(end,y),z,HATCH_W+.043,max(end,y),z+.038)
        # The bronze-levered end doors meet below a narrow centre stop.
        mid=cy+side*.011
        for z in (A+.028,A+.573):
            rect(s,"red",HATCH_W-.025,min(y,mid),z,HATCH_W+.027,max(y,mid),z+.035,.004)
        for d in (mid,y):
            rect(s,"rust",HATCH_W-.033,d-.013,A+.02,HATCH_W+.023,d+.013,A+.603,.003)
        solid(s,"creek-glass",[(HATCH_W,y0,z) for y0,z in ((y,A+.039),
              (mid,A+.039),(mid,A+.581),(y,A+.581))][::side])
        pipe(s,"copper",[(HATCH_W-d,cy+side*h,A+.558) for d,h in
              ((.022,.029),(.076,.029),(.076,.101),(.022,.101))],.006,8)
        for h in (.034,.518): drum(s,"copper",.013,h,h+.061,12,(HATCH_W-.032,y,A),.002)
    finish(s,"sliding-panels",root,display_layer="hatch")
    s=fixed
    # Projecting walnut noses on the upper tread.
    rect(s,"rust",HATCH_W-.064,HATCH_S+.087,A-.043,HATCH_W+.021,HATCH_N-.082,A+.022,.004)
    # The lower cut in the deck curves into a protective soffit.
    for j in range(2):
        x=HATCH_E-.136+j*.134
        arch=[(x,cy+t,A-.506+.282*sqrt(max(0,1-(t/.974)**2))) for t in circle(-.974,.974,48)]
        arch+=[(x,cy+.974,A+.051),(x,cy-.974,A+.051)]
        if j==0: start=arch
        else: loft(s,"tray",[start,arch],smooth=False,caps=True)
    finish(s,"sliding-hatch",root,display_layer="main")

# Assembly: plunge_bath
def plunge_bath(root):
    s=skin()
    z=BATH-.102
    ledgestone(s,6.072,-1.932,15.098,-1.357,STREAM-.604,z,287,"senw",.98,True)
    ledgestone(s,14.549,-1.501,15.112,.225,STREAM-.725,z,547,"senw",.99,True)
    ledgestone(s,6.032,.785,8.273,1.34,STREAM-.693,A_BEAM+.023,812,"senw",.887,True)
    # The cap of the pier comes almost up to the top of the parapet.
    # The second flight behind it is not visible across the plunge pool.
    ledgestone(s,8.252,.743,11.134,1.312,STREAM-.693,RIDGE-.14,718,"senw",.97,True)
    ledgestone(s,6.059,1.173,7.511,3.694,STREAM-.591,A_BEAM+.214,1592,"senw",1.052,True)
    ledgestone(s,6.782,1.09,8.307,1.714,STREAM-.545,A+.009,439,"senw",.974,True)
    ledgestone(s,7.643,2.171,15.194,2.734,STREAM-.475,A+.019,668,"senw",.933,True)
    ledgestone(s,14.517,.21,15.173,2.288,STREAM-.569,A+.019,42,"senw",.924,True)
    for i in range(4):
        x=8.211+i*.743
        slab(s,"pit"+str((i*7+2)%10),x,.713,x+.735,1.351,RIDGE-.153,RIDGE,.012)
    for i in range(11):
        x=6.056+i*.822
        slab(s,"pit"+str((i*7)%11),x,-1.969,x+.818,-1.333,z-.039,BATH,.011)
    for i in range(3):
        y=-1.331+i*.741
        slab(s,"pit5",14.489,y,15.104,y+.733,z-.044,z+.102,.009)
    turn(s,"bed3",[(.048,0),(.107,.013),(.184,.064),(.187,.077),(.175,.076),(.141,.052),(.062,.021),(0,.021)],
         51,(10.659,1.018,RIDGE))
    finish(s,"plunge-stone",root,display_layer="plinth")
    s=skin()
    paint("plunge","29646a",.29,.099,.816)
    # The upper surface is a separate rippled sheet above the flagged bed.
    rect(s,"bed4",6.093,-1.487,z-.654,14.593,.996,z-.586)
    paving(s,6.117,-1.463,14.577,.875,z-.54,5211,.59,2,"bed")
    rows=[]
    for j in range(43):
        y=-1.406+2.231*j/42
        row=[]
        for i in range(135):
            x=6.038+8.589*i/134
            row.append((x,y,z-.066+.0021*sin(y*23+x*3)+.0032*sin(y*12-x*8)*cos(x*2-y)))
        rows.append(row)
    loft(s,"plunge",rows,False)
    # Entry landing at the far end and stone treads behind the thick wall.
    paving(s,13.078,.711,14.578,2.221,BATH,721,.58,1.3,"bed")
    rect(s,"mortar",13.089,.732,STREAM-.152,14.586,2.21,BATH-.054)
    for i in range(15):
        x=8.311+i*.318
        h=A-(i+1)*(A-BATH)/16
        slab(s,"pit"+str((5*i+3)%12),x,1.299,x+.316,2.236,h-.156,h,.007)
        rect(s,"mortar",x+.004,1.321,STREAM-.189,x+.314,2.21,h-.122)
    slab(s,"pit5",7.841,1.275,8.312,2.307,A-.169,A,.006)
    # Open risers and narrow red hangers of the stair over the pool.
    rise=(B-A)/16
    for x in (6.217,7.177):
        rect(s,"red",x-.048,-1.111,B-.127,x+.054,2.129,B-.05,.012)
        rect(s,"rust",x-.066,-1.101,B-.141,x+.066,2.134,B-.117,.005)
    for i in range(15):
        y=-1.167+.215*i
        h=A+(i+1)*rise
        slab(s,"pit"+str(i*7%12),6.105,y-.134,7.269,y+.144,h-.049,h,.006)
        for x in (6.217,7.177):
            rect(s,"rust",x-.017,y-.019,h-.074,x+.016,y+.019,(B-.068 if y>-.919 else B_BEAM+.022),.0031)
            rect(s,"red",x-.024,y-.094,h-.067,x+.024,y+.131,h-.037,.003)
            for u in (y-.062,y+.081):
                drum(s,"copper",.012,h-.078,h-.064,10,(x,u,0),.001)
    finish(s,"plunge-pool",root,display_layer="plinth")

# Assembly: window_boxes
def window_boxes(root):
    # Low planter at the end of the sliding hatch, beyond the clear walkway.
    s=skin()
    x=6.091
    y=-4.507
    z=A+.832
    slab(s,"red",x-.169,y-.894,x+.205,y+.894,z-.024,z+.185,.004)
    slab(s,"edge",x-.177,y-.901,x+.213,y+.901,z+.168,z+.204,.003)
    rect(s,"earth",x-.154,y-.875,z+.199,x+.192,y+.875,z+.212)
    r=[1854]
    for i in range(11):
        spill(s,r,x-.095,y-.798+i*.16,z+.205,True,"porcelain",.27,19)
        for j in range(19):
            a=sample(r,0,tau)
            rad=.106*sample(r,.093,1)
            p=(x-.161+rad*cos(a),y-.798+i*.16+rad*sin(a),z+sample(r,.232,.335))
            rod(s,"stalk",(x-.111,y-.798+i*.16,z+.187),p,.0012,4)
            flowers(s,*p,r,"porcelain",1.387)
        for j in range(6):
            v=y-.794+i*.16+sample(r,-.064,.061)
            t=sample(r,.009,.167)
            p=(x-.228-t*.228,v,z+.165-t)
            tube(s,"stalk",[(x-.106,v,z+.21),(x-.193,v,z+.237),p],.0029,6)
            branch_leaf(s,p,2.421,.13,.019,.074,"wax-leaf0",-.46)
            flowers(s,*p,r,"porcelain",1.051)
    for y0 in (y-.83,y+.83):
        rect(s,"red",x-.181,y0-.03,A+.692,x+.419,y0+.03,A+.738,.002)
        beam(s,"red",(x+.214,y0,A+.701),(5.803,y0,A+.413),.019,.018)
    finish(s,"white-flowers",root,display_layer="main")
    s=skin()
    for x,y,z,m,n in ((.677,-1.131,B+.756,2,16),(3.331,-1.279,B+.767,1,12)):
        slab(s,"tray",x-.716,y-.116,x+1.809,y+(.416 if m==2 else .138),B,z,.02)
        for j in range(m):
            h=z+.36*j
            rect(s,"rust",x-.686,y-.115,h,x+1.786,y+.101,h+.081,.008)
            rect(s,"earth",x-.67,y-.097,h+.042,x+1.724,y+.094,h+.089)
            for i in range(n):
                spill(s,r,x-.596+i*2.193/(n-1),y-.036,h+.068,False,radius=.161,n=18)
                if m==2: spill(s,r,x-.607+i*2.168/(n-1),y-.107,h+.116,False,radius=.186,n=16)
        for xx in (x-.71,x+.02,x+1.11,x+1.806):
            rect(s,"red",xx-.017,y-.107,z-.02,xx+.016,y-.072,z+.795,.003)
        for k in range(3):
            rect(s,"red",x-.724,y-.107,z+k*.388,x+1.813,y-.078,z+.028+k*.388,.004)
    finish(s,"bedroom-planter",root,display_layer="second")

# Assembly: terrace_art
def terrace_art(root):
    # Lipchitz, Mother and Child I. An exterior silhouette study from the
    # bridge, with the crossing return of the infant and a folded plinth.
    # The reverse and the finish of the bronze are interpretive.
    s=skin()
    key="cast-blue"
    clay_form(s,key,[
        (0,0,-.01,0,0),(0,-.01,.007,.189,.151),(.007,-.007,.067,.192,.158),
        (0,0,.129,.174,.131),(.016,.002,.192,.168,.145),(.013,-.005,.249,.164,.139),
        (0,0,.296,.137,.122),(-.006,.014,.364,.172,.158),(0,.02,.469,.195,.17),
        (0,.034,.59,.202,.166),(.007,.041,.708,.185,.156),(.024,.057,.766,.127,.103),
        (.028,.065,.841,.133,.105),(.014,.074,.89,0,0)],52)
    for i in (-1,1):
        # The two gestures do not mirror each other exactly.
        p=[(.125*i,.019,.495,0,0),(.178*i,.015,.543,.073,.101),
           (.234*i,.003,.628,.108,.139),(.291*i,-.003,.708,.109,.115),
           (.373*i,-.041,.793,.095,.099),(.412*i,-.089,.916-.034*i,.076,.068),
           (.45*i,-.132,.994-.039*i,.079,.069),(.468*i,-.147,1.043-.046*i,.06,.052),
           (.473*i,-.158,1.065-.046*i,0,0)]
        clay_form(s,key,p,32,.72+i)
        clay_form(s,key,[(.078*i,-.05,.003,0,0),(.096*i,-.102,.024,.088,.104),
                  (.102*i,-.107,.082,.087,.097),(.091*i,-.069,.126,.076,.094),
                  (.094*i,-.039,.169,0,0)],28)
        oval(s,key,(i*.077,-.152,.559),(.088,.095,.092),24,15)
        for j in range(3):
            ring(s,"cast-edge",.024-j*.005,0,.004,24,7,(i*.075,-.244,.561+j*.005))
        pipe(s,key,[(.17*i,.049,.46),(.18*i,-.113,.432),(.04*i,-.169,.363)],.024,9)
    # Head tipped back. Rounded planes of the lids, nose and mouth.
    oval(s,key,(.007,-.031,.84),(.124,.122,.137),36,22)
    oval(s,key,(-.012,-.107,.818),(.097,.079,.083),31,15)
    oval(s,key,(-.014,-.156,.914),(.023,.039,.039))
    for i in (-1,1):
        oval(s,"cast-high",(-.009+i*.047,-.095,.948),(.026,.017,.009))
        pipe(s,"cast-edge",[(-.014+i*x,-.11+v,z) for x,v,z in
             ((.016,0,.941),(.04,-.004,.956),(.067,.026,.949))],.008,8)
    oval(s,"deep",(-.017,-.172,.864),(.032,.011,.016))
    pipe(s,"cast-edge",[(-.061,-.158,.865),(-.012,-.194,.842),(.024,-.173,.853)],.011,8)
    # Smaller figure high behind the shoulder, embracing the neck.
    oval(s,"cast-edge",(.057,.153,.706),(.136,.103,.144),28,18)
    oval(s,key,(.106,.117,.801),(.098,.074,.092),27,16)
    tube(s,key,curve([(.122,.134,.76),(.19,-.007,.771),(.128,-.144,.731),
                     (.017,-.178,.72),(-.113,-.097,.769)],7),.038,16)
    tube(s,key,curve([(.112,.19,.681),(.18,.233,.517),(.261,.213,.446),(.293,.154,.434)],7),.067,16)
    oval(s,key,(.272,.168,.446),(.085,.095,.068),23,14)
    for i in range(3):
        pipe(s,key,[(-.164,-.067,.115+i*.035),(-.083,-.164,.107+i*.035),
                    (.056,-.167,.119+i*.035),(.142,-.068,.127+i*.035)],.012,9)
    finish(s,"pool-bronze",root,BOWL,.055,display_layer="plinth")
    # Small cast head on a square timber plinth next to the west doors.
    s=skin()
    rect(s,"blackwalnut",-.169,-.167,0,.169,.167,.875,.006)
    rect(s,"cast-high",-.171,-.169,.874,.171,.169,.883,.002)
    r=[39274]
    for i in range(49):
        x=-.164+.0068*i
        for side in (-1,1):
            t=.1675*side
            mat=("walnut","blackwalnut","endgrain","ply","endgrain","walnut")[int(sample(r,0,6))]
            rect(s,mat,x,t-.0008,.015,x+sample(r,.003,.0065),t+.0008,.869)
            rect(s,mat,t-.0037,x,.009,t+.0037,x+.005,.871)
    # Cast head in profile, with the hair drawn back into a small topknot.
    q="cast-high"
    clay_form(s,q,[(0,.036,.875,0,0),(0,.046,.88,.093,.104),(.001,.051,.912,.089,.089),
              (0,.057,.977,.084,.083),(0,.061,1.059,.089,.096),(0,.06,1.127,.09,.095),
              (0,.066,1.202,.078,.073),(0,.067,1.229,0,0)],45)
    clay_form(s,q,[(0,-.095,1.03,0,0),(0,-.072,1.047,.057,.056),
             (0,-.057,1.083,.089,.085),(0,-.025,1.149,.114,.122),
             (.004,-.017,1.214,.123,.129),(0,-.024,1.248,.121,.118),
             (0,-.031,1.299,.126,.119),(.004,-.021,1.346,.104,.115),
             (0,-.016,1.391,.065,.061),(0,.007,1.409,0,0)],49)
    clay_form(s,"cast-blue",[(0,.111,1.073,0,0),(0,.106,1.116,.067,.058),
             (0,.094,1.191,.115,.078),(0,.054,1.252,.132,.117),
             (0,.028,1.293,.139,.144),(0,.006,1.346,.135,.155),
             (.004,.003,1.385,.112,.128),(0,0,1.42,.064,.095),(.003,0,1.43,0,0)],51)
    for i in (-1,1):
        for j in range(7):
            t=j/6
            pts=curve([(.015*i,-.141+t*.116,1.333+.093*t),(.082*i,-.116+.096*t,1.328+.068*t),
                      (.123*i,-.064+.098*t,1.277+.09*t),(.135*i,.021+.063*t,1.243+.074*t),
                      (.108*i,.107+.027*t,1.156+.117*t),(.059*i,.146,1.117+.134*t)],5)
            taper(s,"cast-edge" if j%3 else "cast-blue",pts,.008,.004,7)
        ear=[(i*.127,y,z) for y,z in ((-.017,1.047),(-.032,1.068),(-.031,1.131),
             (-.037,1.198),(-.018,1.24),(.006,1.25),(.023,1.225),
             (.02,1.148),(.004,1.059),(-.017,1.047))]
        oval(s,q,(i*.116,-.008,1.146),(.012,.028,.094),21,18)
        tube(s,q,curve(ear,4),.0097,11)
        oval(s,"cast-edge",(i*.124,-.01,1.18),(.009,.017,.041),19,13)
        for k in (-1,1):
            tube(s,"cast-edge" if k==1 else q,curve([(i*.012,-.148,1.228),
                (i*.041,-.145,1.219+.008*k),(i*.067,-.134,1.219+.009*k),
                (i*.089,-.111,1.23)],6),.0041,9)
        tube(s,q,curve([(i*.012,-.145,1.251),(i*.054,-.148,1.262),
            (i*.077,-.131,1.265),(i*.111,-.098,1.246)],7),.0075,9)
        oval(s,q,(i*.021,-.154,1.163),(.015,.015,.011))
        oval(s,"deep",(i*.014,-.169,1.155),(.006,.005,.0035))
    clay_form(s,q,[(0,-.162,1.149,0,0),(0,-.163,1.157,.014,.025),
              (0,-.162,1.176,.018,.026),(0,-.144,1.224,.012,.016),
              (0,-.142,1.251,.013,.012),(0,-.136,1.269,0,0)],26)
    for i in (-1,1):
        path=[(x,-.15-.003*abs(x)/.03,1.119+i*.006*cos(36*x)) for x in circle(-.034,.034,14)]
        tube(s,"cast-high" if i>0 else "cast-edge",path,.0056,9)
    clay_form(s,"cast-blue",[(0,.008,1.389,0,0),(0,.004,1.415,.037,.038),
        (0,.011,1.446,.045,.042),(.006,.024,1.506,.044,.039),
        (0,.036,1.523,.038,.035),(0,.036,1.532,0,0)],32)
    finish(s,"west-bronze",root,(-8.069,-4.917,A),1.552,display_layer="main")

# Assembly: approach_bridge
def approach_bridge(root):
    # HABS sheet 4: curbs and parapets enclose a central plain slab
    # bordered by stone. Sit the visitor directly on that concrete.
    s=skin()
    rx,lx=25.046,20.371
    rect(s,"undercoat",lx,-10.418,A-.466,rx,-.91,A-.08,.043)
    rect(s,"groove",lx+.069,-10.441,A-.505,rx-.071,-.882,A-.463,.009)
    for x in (lx+.196,21.533,23.921,rx-.2):
        slab(s,"ochre",x-.101,-10.461,x+.099,-.87,A-.701,A-.461,.013)
    # Continuous rolled tops. The finish is darkened under the drip.
    for x in (lx+.104,rx-.104):
        sill(s,x-.103,-10.342,x+.103,-1.018,A-.411,A+.623)
        roll(s,x,-10.281,x,-1.092,A+.606,.1)
        for y in (-9.51,-1.981):
            for d in (-1,1):
                rod(s,"tarnish",(x+d*.093,y,A-.166),(x+d*.129,y,A-.166),.028,18)
    rect(s,"bridge-path",21.484,-9.172,A-.118,23.976,-2.313,A)
    rect(s,"groove",lx+.191,-10.448,A-.13,rx-.191,-.872,A-.073)
    for y in (-9.187,-2.327):
        rect(s,"groove",21.457,y,A-.007,23.996,y+.018,A+.002)
    pavepack(s,[(20.453,-11.816,24.894,-9.166),(20.445,-2.326,24.907,-.802),
                (20.454,-9.166,21.485,-2.326),(23.974,-9.166,24.975,-2.326)],
             A,5196,.529,1.5,"bed")
    for x in (21.468,23.579):
        for y in (-9.16,-2.748):
            rect(s,"granite",x,y,A-.038,x+.415,y+.414,A+.007,.006)
    finish(s,"bear-run-bridge",root,display_layer="site")
    # Returns of the abutments. Flagstone caps are slightly proud of
    # the coursed wall. The lowered inside corner is a small planter.
    s=skin()
    for i,(x,y,u,v,z) in enumerate([
            (14.582,-.398,18.823,.213,A+.537),(15.124,.164,16.341,1.385,A+.348),
            (18.34,-1.666,19.33,-.332,A+.541),(19.204,-1.642,20.572,-.903,A+.539),
            (24.904,-1.606,26.63,-.939,A+.547),(26.319,-1.521,26.914,.219,A+.575),
            (18.541,-11.856,19.179,-10.099,A+.562),(19.068,-10.735,20.542,-10.115,A+.55),
            (24.892,-10.711,26.735,-10.093,A+.535),(26.413,-17.206,26.968,-10.105,A+.546)]):
        ledgestone(s,x,y,u,v,STREAM-.42,z-.102,5281+i*313,"senw",1.173,True)
        thin=v-y>u-x
        n=max(1,round((max(v-y,u-x))/.897))
        for j in range(n):
            a,b=(x,y+j*(v-y)/n) if thin else (x+j*(u-x)/n,y)
            d,e=(u,b+(v-y)/n) if thin else (a+(u-x)/n,v)
            slab(s,"pit"+str((i*5+j)%11),a-.005,b-.004,d+.002,e+.003,z-.127,z,.012)
    for j,(y,v) in enumerate([(-1.508,-.603),(-10.876,-10.187)]):
        ledgestone(s,19.203,y,26.481,v,STREAM-.84,A-.37,28871+j*178,"senw",1.235,True)
    for x,y,u,v in ((19.102,-11.846,20.562,-10.695),(24.816,-.942,26.424,.227),
                    (15.114,.143,16.334,1.19)):
        rect(s,"earth",x+.053,y+.048,A-.206,u-.053,v-.043,A+.315)
    finish(s,"bridge-abutments",root,display_layer="site")

# Assembly: drive_edge
def drive_edge(root):
    s=skin()
    pavepack(s,[(6.077,2.48,10.139,4.933),(7.931,1.937,8.253,2.48),
                (6.162,4.933,6.987,6.203)],
             A,394,.52,1.32)
    rect(s,"mortar",6.108,2.366,A-.457,10.199,5.041,A-.055)
    # Break between house and bridge along the gravel apron.
    r=[17579]
    for i in range(46):
        x=9.227+i*.249
        y=2.761-3.523*min(1,(x-9.23)/11.003)+.129*sin(x*1.533)
        oval(s,"bed"+str(i%9),(x,y,A+.033),(.151,.141,sample(r,.082,.166)),8,6,.186)
    for x,y in ((18.132,5.917),(11.692,7.939),(-1.262,10.127),(-12.361,13.641)):
        rect(s,"drain",x-.339,y-.182,A-.056,x+.342,y+.177,A+.023,.014)
        for i in range(19):
            rect(s,"zinc",x-.305+.033*i,y-.18,A+.021,x-.296+.033*i,y+.174,A+.034)
    finish(s,"entrance-paving",root,display_layer="site")

# Assembly: stream_banks
def stream_banks(root):
    # Non-periodic triangulation. Every boundary vertex is shared with
    # the visible cut below it. The bed need not describe the projecting
    # sandstone slabs: their undercuts have independent overhanging meshes.
    n,m=222,286
    s=skin()
    r=[91265]
    grid=[]
    for j in range(m+1):
        line=[]
        for i in range(n+1):
            x=mix(WEST_BANK,EAST_BANK,(i+(sample(r,-.327,.327) if 0<i<n else 0))/n)
            y=mix(FIELD,HILL,(j+(sample(r,-.306,.306) if 0<j<m else 0))/m)
            line.append(len(s["v"]))
            s["v"].append((x,y,ground(x,y)))
        grid.append(line)
    for j in range(m):
        for i in range(n):
            a,b=grid[j][i:i+2]
            d,c=grid[j+1][i:i+2]
            p,q=s["v"][a],s["v"][c]
            x,y,z=[(u+v)*.5 for u,v in zip(p,q)]
            key=grade_colour(x,y,z)
            other=abs(s["v"][b][2]-s["v"][d][2])
            if abs(p[2]-q[2])>other+sample(r,-.14,.14):
                face(s,key,[a,b,d],True)
                face(s,key,[d,b,c],True)
            else:
                face(s,key,[a,b,c],True)
                face(s,key,[c,d,a],True)
    edge=grid[0]+[line[-1] for line in grid[1:]]+grid[-1][-2::-1]+[line[0] for line in grid[-2:0:-1]]
    rim=[s["v"][index] for index in edge]
    finish(s,"streambed",root,display_layer="terrain")
    s=skin()
    rows=[]
    # A very slight foot setback allows the cut to read against white.
    for depth,move in ((0,1.),(.046,1.),(.079,1.),(.22,1.),(.241,1.),
                       (.303,1.),(.393,1.),(.428,1.),(.611,1.),(.655,1.),(.798,1.),
                       (.826,1.),(.954,1.),(.989,.9997),(1.,.9997)):
        ringpts=[]
        for x,y,z in rim:
            g=z*(1-depth)+min(.084,z*.046)*sin(pi*depth)*swell(x,y,.446+depth)
            if depth==0: g=z
            if depth==1.: g=0.
            ringpts.append((x*move,10+(y-10)*move,g))
        rows.append(ringpts)
    colours=("cut-loam","cut-root","cut-loam","cut-slate","cut-loam","cut-slate",
             "cut-sandstone","cut-slate","cut-coal","cut-slate","cut-sandstone","cut-slate",
             "cut-coal","cut-coal")
    for i,shade in enumerate(colours):
        loft(s,shade,[rows[i+1],rows[i]],smooth=False)
    solid(s,"cut-coal",[(x*.9997,10+(y-10)*.9997,0) for x,y in
          ((WEST_BANK,HILL),(EAST_BANK,HILL),(EAST_BANK,FIELD),(WEST_BANK,FIELD))])
    finish(s,"geological-cut",root,display_layer="terrain")

# Assembly: waterfall_rock
def waterfall_rock(root):
    # Centre of the face under the falls: undercut behind the curtain,
    # slanted courses below, with a fissure running all the way through.
    s=skin()
    r=[63529]
    cuts=(-11.271,-10.242,-9.923,-9.33,-8.844,-8.375,-7.41,-6.692,-6.496,-5.715,
          -4.957,-4.273,-3.91,-3.667,-3.244,-2.71,-2.203,-1.384)
    layers=[(.116,2.002),(.78,.796),(1.481,1.213),(1.632,1.388),(1.917,1.444),
            (2.677,1.639),(2.924,1.432),(3.411,1.696),(3.879,1.536),(4.113,1.552),
            (4.209,1.336),(4.46,.363),(4.568,.111),(4.953,.027),(5.22,.099),
            (5.781,.013),(6.596,-.021),(6.877,.056),(6.953,.199),(6.968,1.396)]
    for n,(a,b) in enumerate(zip(cuts,cuts[1:])):
        width=b-a
        joggle=sample(r,-.269,.23)
        proj=sample(r,-.154,.043)
        total=max(6,round((b-a)*8))
        outline=[]
        for i in range(total+1):
            t=i/total
            y=mix(a,b,t)+sample(r,-.11,.11)*width/total
            outline.append((y,sample(r,-.076,.079),sample(r,-.061,.048)))
        for j,(z,d) in enumerate(layers):
            for i,(y0,w,g) in enumerate(outline):
                tilt=(7-z)*joggle*.315
                y=y0+tilt+.053*sin(3.05*z+y0)*sin(y0*.426+1)
                x=rim_x(y0)+d+w+(.034 if n%3 else -.026)+sample(r,-.039,.073)
                x+=proj+.035*sin(3.8*z+1.32*y0)
                if i==0 or i==total:
                    x+=.048 if i==0 else .075
                if j>16: x=max(x,rim_x(y)-.097)
                h=z+.09*(x+5)+g+sample(r,-.057,.054)
                if j>=15: h=min(STREAM-.008,z+.031*sin(9.47*y)+.068*sin(y*2.124)+g)
                if j==0: h=.201
                s["v"].append((x,y,h))
                if i==0 or j==0: continue
                e=len(s["v"])-1
                base=e-total-1
                wet=j<14 or sin(y*6.63)+.24*cos(y*17)<.62
                shade="rock"+str((n+j//2)%10)
                if wet: shade="wet-boulder" if j<12 or n%3==0 else "wet-shale"
                if j==11 or j==7: shade="deep"
                if j>12 and sample(r)<.116+.199*(not wet): shade="moss"+str(int(sample(r,0,8)))
                face(s,shade,[base-1,e-1,e],False)
                face(s,shade,[base-1,e,base],False)
    # The two sandstone ledges below the living-room corner. The upper
    # wafer supports the masonry; the open shadow between is intentional.
    for entry in [
        (-6.441,-2.993,7.226,2.321,1.825,2.57,-.126,.028,.104,False,.182),
        (-7.214,-4.772,7.162,1.664,1.27,2.799,.103,.068,.054,False,.108),
        (-8.867,-3.527,7.047,1.832,1.943,2.416,-.189,.052,.143,False,.524),
        (-9.959,-3.124,7.378,2.51,1.678,2.614,-.169,.163,.253,False,.441),
        (-6.412,-3.941,7.164,1.488,.907,2.586,.047,.082,.016,False,.087),
        (-7.133,-5.846,6.891,.941,.391,2.566,.229,.012,.296,True,.079),
        (-6.501,-4.992,4.491,1.285,.993,1.297,-.216,-.162,.188,True,.203),
        (-8.571,-3.323,4.076,1.091,2.109,1.661,-.289,.062,.319,True,.465),
        (-7.518,-4.668,2.981,1.738,1.921,1.653,.198,.089,.214,True,.261),
        (-7.667,-3.542,1.971,2.375,1.845,1.611,-.061,.138,-.054,True,.199),
        (-9.78,-4.865,3.126,1.857,1.323,2.082,-.166,.076,.345,False,.309),
        (-9.727,-4.537,2.067,1.947,1.265,1.964,-.255,.154,.088,True,.251),
        (-11.902,-5.803,2.625,1.457,1.157,1.982,.027,.029,.348,False,.374),
        (-11.316,-5.934,1.815,1.778,1.092,1.322,-.034,.216,.065,True,.401),
        (-6.01,-2.096,5.696,1.438,1.874,4.091,-.064,.087,.193,True,.398),
        (-7.448,-2.377,5.877,1.414,1.332,4.198,.264,.076,.262,False,.612),
        (-6.121,-7.21,1.962,.748,.919,1.536,-.138,.378,.096,True,.102),
        (-5.468,-8.137,1.352,.785,.734,1.091,.037,.133,-.061,True,.165),
        (-4.307,-8.638,1.601,.923,.787,1.341,.117,.245,.177,True,.201),
        (-3.443,-9.816,3.035,1.233,1.193,2.724,-.053,.425,.201,True,.423),
        (-2.268,-10.417,6.825,.658,.931,2.155,-.018,.431,-.061,True,.373),
        (-1.256,-11.091,7.507,1.076,1.284,2.387,-.051,.173,-.14,False,.608),
        (-1.947,-11.998,5.582,1.537,1.596,2.909,.082,.161,-.292,True,.497),
        (-1.695,-11.342,3.154,2.015,1.647,2.734,-.317,.16,-.134,True,.517)]:
        shale(s,r,*entry,n=29)
    # Scalloped recess behind the water. Offset the lower beds from the
    # upper joint to pick up return light between the falling threads.
    for j in range(10):
        y=-9.833+.487*j
        for k in range(3):
            x=rim_x(y)+.911+.209*sin(k*2.227+j*1.447)
            z=2.038+1.129*k+.153*sin(j*1.213+k)
            shale(s,r,x,y,z,.635,.539,1.391,.213,.146,.049,True,.097,n=13)
    # The base cut has no negative elevations. Cut away hidden rock tips.
    s["v"]=[(x,y,max(.087,z)) for x,y,z in s["v"]]
    cleave(s,33614,.144,3,.156)
    finish(s,"bear-run-overhang",root,display_layer="terrain")

# Assembly: creek_stones
def creek_stones(root):
    s=skin()
    r=[54482]
    for x,y,a,b,h in [(-14.671,-5.78,2.113,1.372,2.921),(-16.49,-6.28,1.856,1.281,1.693),
                      (-19.69,-7.383,1.911,1.383,1.226),(-23.777,-8.316,2.137,1.544,1.948),
                      (-6.107,-11.831,1.903,1.706,2.032),(-8.678,-11.606,1.852,.917,1.764),
                      (-14.484,-9.807,2.267,1.238,1.364),(-21.356,-13.592,2.486,1.951,1.63)]:
        shale(s,r,x,y,h,a,b,h-.236,sample(r,-.27,.29),.036,.154,h<1.81,.456,n=22)
    for k in range(227):
        x=sample(r,WEST_BANK+1.29,EAST_BANK-1.53)
        side=k%2
        y=(northbank(x)-.076 if side else southbank(x)+.077)+sample(r,-.911,.917)
        if x>-6.781 and side and x<26.197: continue
        if not side and 18.467<x<27.283: continue
        h=ground(x,y)
        if x>rim_x(y) and h<STREAM-.68: continue
        if x<rim_x(y) and h>4.218: continue
        d=sample(r,.19,.776)
        z=max(POND+.026,h)+d*sample(r,.223,1.188)
        if x>rim_x(y): z=max(STREAM-.066,z)
        shale(s,r,x,y,z,d*sample(r,.869,1.55),d,sample(r,1.324,2.111)*d,
              sample(r,0,pi),sample(r,-.261,.241),sample(r,-.196,.28),z<1.7,
              sample(r,.02,.726),n=11)
    for k in range(46):
        x=sample(r,-24.725,-10.895)
        y=sample(r,southbank(x),northbank(x))
        d=sample(r,.237,1.011)
        shale(s,r,x,y,POND+sample(r,-.081,.197),d,d*.51,d*.937,
              sample(r,-.6,.6),.049,.065,True,.037,n=9)
    s["v"]=[(max(WEST_BANK+.014,x),y,max(.089,z)) for x,y,z in s["v"]]
    cleave(s,71492,.265,2,.121)
    finish(s,"water-worn-stones",root,display_layer="terrain")
    s=skin()
    # Underwater gravel is relatively dense in the foreground of the bridge.
    for j in range(2165):
        x=sample(r,-4.962,EAST_BANK-.141)
        y=sample(r,southbank(x)-.279,northbank(x)+.209)
        z=ground(x,y)
        if z>STREAM+.042: continue
        w=.016+sample(r)**3*.114
        oval(s,"bed"+str(int(sample(r,0,10))),(x,y,z+w*.146),(w,w*sample(r,.468,.941),
             w*sample(r,.232,.58)),7,4,.143)
    finish(s,"submerged-gravel",root,display_layer="terrain")

# Assembly: driveway_cut
def driveway_cut(root):
    s=skin()
    r=[35264]
    # Exposed bedding begins behind the low entrance canopy. Strata run
    # through multiple faces and dive into the ground at the far end.
    for j in range(8):
        x=WEST_BANK+.176
        while x<EAST_BANK-.36:
            u=min(EAST_BANK-.034,x+sample(r,1.306,3.811))
            cx=(x+u)/2
            y=back_cut(cx)
            tip=terrace_grade(cx,y+1.448)
            floor_z=A+max(0,-cx-10)*.045
            interval=(tip-floor_z)/8
            phase=swell(cx,y,.32)
            py=y+.701+.057*j+.157*phase+sample(r,-.221,.188)
            top=floor_z+interval*(j+1)+sample(r,-.087,.283)+.226*phase
            rh=sample(r,.82,1.28)
            if j==0: rh+=.357
            az=atan2(back_cut(u)-back_cut(x),u-x)
            shale(s,r,cx,py,top,(u-x)*.614,rh,interval+sample(r,.516,.897),
                  az,sample(r,-.086,.094),sample(r,-.081,.119),
                  j<4 and sample(r)<.57,.116+.44*(j/7)**2,.261,1,14)
            x=u
    for j in range(79):
        x=sample(r,WEST_BANK+1.077,EAST_BANK-.791)
        y=back_cut(x)
        z=ground(x,y-.325)
        az=atan2(back_cut(x+.51)-back_cut(x-.51),1.02)
        d=sample(r,.168,.631)
        shale(s,r,x,y-.389,z+sample(r,.06,.524),d*1.396,d,
              d*1.819,az,.031,.241,False,.492,n=11)
    for x,y,z,r1,r2,h in [(-16.132,9.127,WEST+.179,2.464,1.029,1.693),
                           (-16.221,8.459,12.381,2.313,1.571,2.331),
                           (-15.632,7.877,11.052,2.715,2.008,2.292),
                           (-15.697,7.352,9.671,2.808,1.868,2.936),
                           (-12.194,4.313,9.86,1.974,1.769,3.271),
                           (-10.423,3.159,9.814,1.696,1.92,2.946)]:
        shale(s,r,x,y,z,r1,r2,h,.072,.112,.604,False,.758,n=24)
    s["v"]=[(max(WEST_BANK+.003,min(EAST_BANK-.003,x)),y,z) for x,y,z in s["v"]]
    cleave(s,2624,.367,2,.124)
    # Leave the visible opening between the eastern flank of the north
    # bridge and the first flight where the drive meets the bluff.
    for j,(x,y,z) in enumerate(s["v"]):
        w=scurve((x-1.918)/1.481)*scurve((7.801-x)/1.976)*scurve((y-8.273)/1.004)
        if 4.335<x<15.331 and 7.46<y<13.075:
            d=scurve((x-4.335)/2.428)*scurve((15.331-x)/1.932)
            top=through(x,BROW)+.213
            y+=d*scurve((top+.117-y)/1.68)*.613
            s["v"][j]=(x,y,z)
        if -20.713<x<-15.179 and 4.735<y<11.862:
            snout=scurve((x+20.713)/.932)*scurve((-15.179-x)/2.696)
            cap=A+.167+.45*(y-8.28)+.047*sin(x*7.844-y*4.88)
            s["v"][j]=(x,y,min(z,mix(z,cap,snout)))
        if w>0 and z>B-.335:
            s["v"][j]=(x,y,mix(z,B-.334+.106*sin(2.19*x+y)+.017*sin(6*y),w))
    finish(s,"sandstone-bluff",root,display_layer="terrain")
    s=skin()
    # Angular splash marks of stone and twigs at either edge of the drive.
    for j in range(3561):
        x=sample(r,-25.91,29.922)
        a=through(x,DRIVE_EDGE)
        b=back_cut(x)
        y=sample(r,a+.309,b-.951)
        z=ground(x,y)+.002
        if z<A-.083 or z>A+1.13: continue
        w=sample(r,.009,.042)
        oval(s,("grit","bed1","bed4","bed7","loam7")[j%5],(x,y,z),
             (w,w*.617,w*sample(r,.341,.674)),6,3,.113)
    finish(s,"crushed-rock",root,display_layer="terrain")

# Assembly: bear_run
def bear_run(root):
    paint("bear-run","385c59",.348,.138,.613)
    paint("millpond","385355",.305,.155,.887)
    paint("pool-depth","243937",.047,.472)
    paint("wake","83aba9",.203,.235,.695)
    paint("whitecap","e7f3f2",.035,.23,1,.136)
    paint("froth","bfcfcd",.097,.191,.716,.069)
    paint("ice","94bbbf",.201,.22,.482,.075)
    paint("cascade","baccce",.242,.171,.467,.109)
    paint("fall-lace","e8f0ef",.157,.239,.682,.189)
    s=skin()
    # Distinct water levels, cut off by rock at all edges except where
    # Bear Run enters and leaves the visible patch of forest.
    for lower in (False,True):
        rows=[]
        nx=233 if lower else 322
        ny=164 if lower else 118
        for j in range(ny+1):
            y=mix(-16.466 if lower else -11.382,-1.066 if lower else -.034,j/ny)
            a,b=(WEST_BANK,rim_x(y)+.91) if lower else (rim_x(y)-.025,EAST_BANK)
            row=[]
            for i in range(nx+1):
                x=a+(b-a)*i/nx
                z=surface(x,y,lower)
                if not lower and y>-1.961 and 5.97<x<15.132:
                    z=min(z,STREAM-.597*scurve((y+1.935)/.503))
                if lower and y>-.486: z=POND-.049
                row.append((x,y,z))
            rows.append(row)
        loft(s,"millpond" if lower else "bear-run",rows,False)
        side=[row[0 if lower else -1] for row in rows]
        # Close the vertical cut down to the bank only. No glass
        # under the visible cut and no overlapping sheet inside the rock.
        low=[(x,y,min(ground(x,y),z)-.047) for x,y,z in side]
        loft(s,"pool-depth",[side,low] if lower else [low,side],False)
        finish(s,"creek-below" if lower else "creek-above",root,display_layer="water")
        s=skin()
    r=[6462]
    for j in range(281):
        x=sample(r,-26.23,-5.714)
        y=sample(r,southbank(x),northbank(x))
        length=sample(r,.095,1.572)
        line=[]
        for k in range(13):
            u=max(WEST_BANK+.044,x-k*length/12)
            v=y+.052*sin(x*3+k*.291)-.23*k*length/12
            line.append((u,v,surface(u,v,True)+sample(r,-.001,.014)))
        tube(s,"wavelet" if j%8 else "wake",line,[.009*(.72+.597*sin(pi*i/12)) for i in range(13)],4)
    for j in range(148):
        x=sample(r,-23.241,-5.757)
        y=sample(r,southbank(x),northbank(x))
        if x>rim_x(y): continue
        ripple(s,r,x,y,sample(r,.136,.477),True,sample(r,.239,.844))
    for j in range(216):
        x=sample(r,-5.203,29.888)
        y=sample(r,southbank(x),northbank(x))
        if x<rim_x(y)+1.28: continue
        direction=sample(r,-.129,.172)
        ps=[]
        for k in range(9):
            u=x-.112*k
            v=y+direction*k*.112+.019*sin(k*.49)
            ps.append((u,v,surface(u,v)+sample(r,.001,.012)))
        tube(s,"wavelet" if j%8 else "wake",ps,[.004+.005*sin(pi*i/8) for i in range(9)],4)
    for x,y in ((6.022,-5.34),(6.279,-5.355),(6.093,-3.646),(6.279,-3.669),
                (14.939,-1.979),(20.554,-1.477),(2.107,-2.857)):
        for j in range(3): ripple(s,r,x,y,.146+j*.111,False,j*.429+.459)
    finish(s,"capillary-waves",root,display_layer="water")

# Assembly: cataract
def cataract(root):
    # A still instant between two levels. Fine filaments break apart
    # towards the bottom; the large faces have their own, independent
    # surface tangents. Only the wet crest is continuous with the stream.
    s=skin()
    r=[631]
    end=sqrt((STREAM-.04-POND)/4.905+.066**2)-.066
    for n,(start,stop,speed) in enumerate(CHUTES):
        m=max(8,round(abs(start-stop)/.017))
        if n<3:
            # Little rills running on the gently falling slab before spilling.
            run=[]
            for k in range(41):
                t=k/40
                row=[]
                for i in range(9):
                    y=mix(start,stop,i/8)+.051*sin(t*7.3)*(1-t)
                    x=mix(rim_x(y)+.073,drop_edge(y),t)
                    z=surface(x,y)-.081*scurve((y+6.397)/.734)*t
                    row.append((x,y,z+sample(r,-.005,.012)))
                run.append(row)
            loft(s,"ice",run,False)
        rows=[]
        for i in range(m+1):
            t=i/m
            y=mix(start,stop,t)
            v=speed+.054*sin(26.31*y)+.014*sin(122.182*y)
            angle=.487*sin(3.761*y)
            row=[]
            for j in range(63):
                u=j/62
                time=(end+.023)*u
                q=flow_point(y,v,time,angle,.027*sin(y*21))
                fl=.023*(.33+u)
                row.append(len(s['v']))
                s['v'].append((q[0]+sample(r,-fl,fl),q[1]+sample(r,-fl,fl)*.484,
                            q[2]+sample(r,-.021,.019)))
            rows.append(row)
            if i==0: continue
            for j in range(62):
                if i in (1,m-1) and j>32 and sample(r)<.227: continue
                k=sample(r)
                if j>10 and ((i*3+n)%7==0 or i==m or i<2) and k<.584: continue
                foam=.594*sin(35*y+.057*j)+.188*sin(213*y+.246*j)+.131*sin(.48*j+15*y)
                if j<8: shade="ice"
                else: shade="ice" if foam<-.368 else "cascade" if foam<.23 else "fall-lace"
                if n<3 and (k<.239 or i<4) and j>16: continue
                p,q=rows[i-1],rows[i]
                face(s,shade,[p[j],p[j+1],q[j+1],q[j]],True)
        # Shattered transparent fringe. Some rivulets accelerate clear of
        # the rock before the rest reaches the pool.
        for i in range(int((start-stop)*23)+2):
            y=sample(r,stop-.081,start+.076)
            v=speed*sample(r,.692,1.324)
            drift=sample(r,-.105,.159)
            a=sample(r,0,tau)
            radius=sample(r,.006,.019)
            steps=35
            arc=[]
            weights=[]
            for j in range(steps):
                t=end*j/(steps-1)
                x,u,z=flow_point(y,v,t,a,drift)
                arc.append((x-.022+sample(r,-.024,.012),u+sample(r,-.017,.017),z))
                weights.append(radius*sample(r,.551,1.391)*(1.16-.56*t))
            tube(s,("ice","froth","fall-lace","cascade")[i%4],arc,weights,5)
            # Bright droplets in falling clusters. The stream stretches
            # them vertically and flicks the occasional larger drop aside.
            for j in range(11):
                t=sample(r,.109,end)
                x,u,z=flow_point(y,v,t,a,drift)
                w=sample(r,.0042,.017)
                x-=sample(r,.001,.317)*t
                u+=sample(r,-.21,.211)*t
                oval(s,"whitecap" if j%2 else "ice",(x,u,z),(w,w,w*(1+3.58*t)),5,3)
    finish(s,"bear-run-falls",root,display_layer="water")
    s=skin()
    for n,(a,b,speed) in enumerate(CHUTES):
        for j in range(36):
            y=sample(r,b,a)
            p,q,z=flow_point(y,speed*sample(r,.871,1.154),end,0,sample(r,-.188,.188))
            x=p-sample(r,-.321,.434)
            v=q+sample(r,-.214,.234)
            w=sample(r,.026,.148)
            h=surface(x,v,True)
            oval(s,"froth" if j%3 else "whitecap",(x,v,h+.037),(w*1.8,w*1.169,w*.628),8,4,.217)
            if j%8==0: ripple(s,r,x,v,sample(r,.286,1.639),True,sample(r,1.1,2.335))
            # A low fan of spray. Droplets leave the impact zone at
            # different angles under the same gravitational acceleration.
            f=sample(r,0,tau)
            rise=sample(r,1.466,3.536)
            lateral=sample(r,.212,2.061)
            for k in range(7):
                t=sample(r,0,2*rise/9.81)
                u=x+lateral*t*cos(f)
                vv=v+lateral*t*sin(f)
                dz=rise*t-4.905*t*t
                d=sample(r,.005,.024)
                oval(s,"fall-lace" if k%3 else "whitecap",(u,vv,h+dz),(d,d,d*1.42),5,3)
        # Disturbed top just before the drop.
        for j in range(10):
            y=sample(r,b-.048,a+.043)
            line=[]
            for k in range(12):
                x=drop_edge(y)+.75-.068*k
                v=y+.192*(11-k)/11+.023*sin(k*1.074)
                if x<rim_x(y)-.051: continue
                line.append((x,v,surface(x,v)+sample(r,0,.017)))
            if len(line)>1:
                tube(s,"wake" if j%3 else "ice",line,[.002+.007*k/11 for k in range(len(line))],4)
    finish(s,"waterfall-spray",root,display_layer="water")

# Assembly: hearth_outcrop
def hearth_outcrop(root):
    furnishings()
    s=skin()
    # Bear Run's exposed sandstone breaks through the polished paving.
    # Unlike the river ledges this surface is almost flush at the toe.
    r=[711]
    for x,y,h,r1,r2,d,ang,u,v in [
        (-4.038,1.94,.213,.674,.661,.306,.276,-.059,.026),
        (-3.731,1.994,.162,.456,.561,.218,-.082,-.042,.055),
        (-3.11,2.287,.126,.592,.488,.219,-.25,-.097,.033),
        (-3.947,2.986,.174,.747,.446,.249,-.087,-.133,-.013),
        (-3.456,3.104,.123,.726,.413,.289,.147,-.057,.127),
        (-3.177,3.219,.082,.542,.469,.187,.183,-.073,-.004),
        (-3.768,3.561,.056,.76,.268,.166,-.078,-.06,.02)]:
        shale(s,r,x,y,h+1,r1,r2,d,ang,u,v,False,0,.845,.46,24)
    cleave(s,3168,.049,3,.081)
    s["v"]=[(x,y,z-1.025) for x,y,z in s["v"]]
    # Restore a small crown to the outcrop just before the grate.
    for i,(x,y,z) in enumerate(s["v"]):
        s["v"][i]=(x,y,z+.068*max(0,1-abs(y-2.024)*.877))
    for i,slot in enumerate(s["slots"]):
        s["slots"][i]=s["keys"].setdefault("hearthstone" if i%13 else "bed3",len(s["keys"]))
    finish(s,"living-rock",root,(0,0,A),display_layer="main")
    s=skin()
    rect(s,"soot",-5.34,1.649,A-.071,-4.354,2.966,A+.267,.011)
    for j in range(11):
        a=j*.096
        rect(s,"tray-iron",-5.338+a,1.649,A+.224,-5.31+a,2.966,A+.29,.004)
    for j in range(16):
        y=1.641+j*.087
        rect(s,"tray-iron",-5.324,y,A+.286,-4.343,y+.019,A+.327,.005)
        rect(s,"rust",-4.393,y,A+.288,-4.347,y+.023,A+.314,.002)
    # The rear of the nearly semicircular throat is lined in burnt brick.
    for j in range(14):
        z=A+.27+.066*j
        for i in range(13):
            a=pi+(i-.5*(j%2))*pi/13
            b=a+pi/13
            x=-4.63
            turn(s,("soot","deep","tray-iron","soot","burnt")[int(sample(r,0,5))],
                 [(.606,z+.001),(.606,z+.063),(.689,z+.063),(.689,z+.001),(.606,z+.001)],
                 4,(x,2.306,0),(a+.002,b-.002),False)
    rect(s,"tray-iron",-4.582,1.697,A+1.151,-4.522,2.964,A+1.203,.003)
    rect(s,"soot",-5.307,1.703,A+1.169,-4.534,2.93,A+1.193)
    slab(s,"tile",-4.993,1.612,-4.304,3.084,A+.194,A+.236,.016,.027)
    finish(s,"hearth-grate",root,display_layer="main")

# Assembly: suspended_kettle
def suspended_kettle(root):
    # A balanced cradle. The pivot and two straps are independent from
    # the hemispheres and mouth, so the kettle can be turned into the fire.
    furnishings()
    s=skin()
    key="carmine"
    n=80
    # Rims touch at the equator but the rolled seam is proud of both.
    for lo,hi in ((-.5*pi,.001),(.002,1.141)):
        turn(s,key,[(.267*cos(a),.267*sin(a)) for a in circle(lo,hi,26)],n)
    ring(s,"red",.267,.0006,.0028,n,7)
    turn(s,key,[(.114,.241),(.098,.251),(.103,.255),(.102,.262),
                (.087,.263),(.087,.25),(.105,.235)],n)
    turn(s,"soot",[(.087,.251),(.09,.231),(.11,.226),(0,.214)],n)
    for a in (-1,1):
        rod(s,"red",(0,.254*a,0),(0,.293*a,0),.033,24)
        rod(s,"tarnish",(0,.291*a,0),(0,.305*a,0),.012,16)
        for i in range(6):
            u=i*tau/6
            rod(s,"copper",(.021*sin(u),.281*a,.021*cos(u)),
                (.021*sin(u),.29*a,.021*cos(u)),.0039,8)
        x=.024*a
        rect(s,"red",x-.009,.282*a-.007,-.011,x+.009,.282*a+.007,.756,.002)
        rect(s,"red",min(x,0)-.012,.282*a-.011,.663,max(x,0)+.012,.282*a+.011,.792,.002)
        beam(s,"red",(x,.282*a,.745),(x,.144*a,.859),.016,.019)
        rod(s,"red",(x,.271*a,.736),(x,.29*a,.736),.022,18)
        rod(s,"copper",(x+.009,.283*a,.745),(x+.018,.283*a,.745),.005,9)
        rect(s,"red",x-.013,.143*a-.008,.815,x+.013,.143*a+.008,.905,.002)
    for z in (.74,.894):
        rect(s,"red",-.032,-.299,z-.014,.037,.41,z+.017,.003)
        for x in (-.03,.031):
            rect(s,"red",x-.008,-.134,z-.019,x+.008,.184,z+.024,.003)
    for z in (.657,.889):
        drum(s,"scarlet",.034,z-.043,z+.051,24,(0,.452,0),.006)
        rect(s,"rust",-.107,.421,z-.036,.006,.474,z+.04,.004)
    drum(s,"red",.018,-.187,.988,24,(0,.451,0),.004)
    drum(s,"copper",.031,.807,.825,24,(0,.451,0),.003)
    rect(s,"red",-.07,.383,-.195,.074,.513,-.151,.003)
    finish(s,"kettle-and-crane",root,(-4.465,1.167,A+.704),display_layer="main")
    s=skin()
    # Red finish on the suspended steel return of the ceiling. Each
    # tray turns twice at the glazed corner, with a rolled leading edge.
    for i in range(3):
        z=A+1.817+.193*i
        a=-4.164-.019*i
        b=-4.731+.024*i
        y=.035+.042*i
        slab(s,"sunny",b,y,a,5.586,z-.025,z+.026,.011,.094)
        slab(s,"sunny",a-.246,y,a+.096,5.51,z-.025,z+.026,.016,.071)
        rect(s,"cream",b+.042,y+.044,z+.02,a+.033,5.47,min(B_BEAM,z+.181),.005)
        turnx=a+.093
        p=[(b+.074,y+.241),(b+.074,y+.134)]
        p.extend([(b+.188-.114*cos(t),y+.134-.114*sin(t)) for t in circle(.031,pi/2,14)])
        p.extend([(turnx-.111+.112*sin(t),y+.136-.116*cos(t)) for t in circle(.001,pi/2,14)])
        p.extend([(turnx,3.716),(turnx,5.519)])
        ribbon(s,"red",p,.029,z+.015,.036)
        tube(s,"edge",[(x,v,z-.016) for x,v in p],.007,8)
        if not i:
            turn(s,"brass",[(0,0),(.041,0),(.086,.027),(.092,.06),(.085,.062),(.079,.036),(0,.008)],
                 31,(b+.19,y+.038,z+.019))
    # Carved shelf and built-in framed panels on either side of the recess.
    timber(s,"walnut",-4.671,2.893,A+1.427,-4.243,5.48,A+1.464,2)
    for y in (2.931,4.851):
        timber(s,"cream",-4.673,y,A+1.461,-4.327,y+.548,A+1.784)
        for a,b,k in ((.058,.045,"ebony"),(.067,.052,"walnut"),(.08,.063,"carbon-paper")):
            rect(s,k,-4.33,y+a,A+1.467+b,-4.33+a*.198,y+.548-a,A+1.778-b)
    for y in (3.639,3.938,4.269,4.568):
        timber(s,"heartwood",-4.659,y,A+1.471,-4.493,y+.29,A+1.778)
        rod(s,"tarnish",(-4.507,y+.261,A+1.628),(-4.472,y+.261,A+1.628),.007,10)
    finish(s,"hearth-soffit",root,display_layer="main")

# Assembly: living_light
def living_light(root):
    furnishings()
    s=skin()
    paint("diffuser","fff1d4",.021,.664,1,1.206)
    paint("sunlight","ffce7e",.013,.466,1,4.05)
    # Stepped, recessed ceiling screen, 19 to 12 proportion of frames
    # on the detail sheet. The upper cove light clears the lower rails.
    rect(s,"cream",-1.995,-1.995,.127,1.995,1.995,.139)
    for i in range(4):
        begin=len(s["v"])
        for j,d in enumerate((1.988,1.895,1.268,1.219)):
            w=(.045,.033,.069,.025)[j]
            r=d+w*.482
            z=-.006 if j==0 else .004 if j<3 else .016
            timber(s,"ebony" if j<2 else "burnt",-r,-d-w/2,z,r,-d+w/2,z+.052)
            rect(s,"heartwood",-r,-d-w*.482,z-.003,r,-d-w*.18,z+.005,.001)
        for j in (-1,1):
            x=.794*j
            for delta in (-.046,.046):
                timber(s,"heartwood",x+delta-.019,-1.974,.012,x+delta+.019,-1.281,.044)
            rect(s,"burnt",x-.061,-1.944,.045,x+.061,-1.304,.054)
        for x in [-1.275,1.275]:
            rect(s,"ebony",x-.036,-1.964,.005,x+.031,-1.261,.049)
        # Diffusers have a toothed edge and continuous recessed lighting.
        rect(s,"diffuser",-1.895,-1.909,.056,1.895,-1.295,.073,.003)
        rect(s,"ebony",-1.287,-1.32,.063,1.299,-1.205,.127,.003)
        rect(s,"sunlight",-1.201,-1.206,.089,1.208,-1.17,.116,.004)
        rect(s,"sunlight",-1.205,-1.184,.12,1.201,-1.126,.124,.001)
        for j in range(113):
            x=-1.864+.03329*j
            rect(s,"ebony",x-.0056,-1.918,.024,x+.0056,-1.857,.062,.001)
        move_skin(s,(0,0,0),i*pi/2,0,begin)
    finish(s,"living-light-screen",root,(-1.663,.425,A+2.402),display_layer="second")
    # Retain the concealed plaster return in the reveal to the screen.
    s=skin()
    for i in range(4):
        first=len(s["v"])
        rect(s,"cream",-2,-2.019,-.116,2,-1.977,.105,.008)
        rect(s,"ebony",-1.982,-1.989,-.092,1.982,-1.966,.044,.004)
        move_skin(s,(0,0,0),i*pi/2,0,first)
    finish(s,"plaster-cove",root,(-1.663,.425,A+2.402),display_layer="second")
    s=skin()
    for y in (-3.323,-2.637,3.249):
        slab(s,"wax",-5.067,y-.328,1.939,y+.328,B_BEAM-.054,B_BEAM+.015,.026,.052)
        timber(s,"veneer",-4.698,y-.317,B_BEAM-.058,1.918,y-.294,B_BEAM-.052)
    # Shallow registers and square pin fittings of the main-light feed.
    for x in (-4.12,1.421):
        for j in range(19):
            xx=x+.0142*j
            rect(s,"groove",xx,-3.188,B_BEAM-.057,xx+.006,-3.099,B_BEAM-.05)
    finish(s,"living-ceiling",root,display_layer="second")

# Assembly: carpet_field
def carpet_field(root):
    furnishings()
    s=skin()
    carpet(s,-3.556,-1.291,2.493,3.534,A)
    finish(s,"small-rug",root,display_layer="main")

# Assembly: living_furniture
def living_furniture(root):
    furnishings()
    s=skin()
    # The two banks of cushions meet at right angles. The narrow ledge
    # along the steel windows is continuous behind their backs.
    divan(s,(-4.653,-1.041,A+.009),3.283,pi/2,6,(1,4))
    divan(s,(-1.536,-7.194,A+.006),5.834,pi,9,(3,6))
    for y in (-2.864,.283):
        timber(s,"veneer",-5.392,y-.093,A+.679,-4.773,y+.08,A+.79,2)
        rect(s,"wine-cloth",-4.873,y-.146,A+.316,-4.666,y+.142,A+.644,.037)
    for y in (-2.188,):
        cushion(s,"flame",(-4.331,y,A+.555),.412,.356,.135,1.995,-.991,False,
                "piping",["wool",None,None,None,"plum"])
    timber(s,"veneer",-4.533,-7.686,A+.97,1.483,-7.388,A+1.035,1)
    # A low movable bench parallel to the river glazing.
    timber(s,"heartwood",-2.548,-6.673,A+.015,-1.437,-6.24,A+.348,1)
    timber(s,"satin",-2.592,-6.709,A+.343,-1.399,-6.192,A+.387,1)
    timber(s,"walnut",-1.289,-6.689,A+.033,-.744,-6.218,A+.368)
    timber(s,"veneer",-1.353,-6.721,A+.364,-.699,-6.16,A+.413,1)
    finish(s,"living-divans",root,display_layer="main")
    s=skin()
    coffee(s,(-3.702,-1.305,A+.016),.628,1.382,.42)
    side_table(s,-4.046,-2.395,A+.017,.319,.347)
    side_table(s,-3.102,-.652,A+.017,.334,.287)
    side_table(s,-4.081,-.206,A+.017,.314,.317)
    side_table(s,-3.937,-6.442,A,.516,.373)
    for x,y,key in [(-2.853,-1.393,"flame"),(-2.853,-1.986,"ochre-cloth"),
                    (-1.279,-5.953,"ochre-cloth"),(-1.935,-5.953,"flame")]:
        footstool(s,(x,y,A+.017),.587,.575,key,0,False)
    for i in range(3):
        footstool(s,(-3.48+.594*i,-.094,A+.019),.581,.549,"ochre-cloth",0,True)
    plaid(s,-2.915,-.118,A+.432)
    lounge_chair(s,(1.135,-3.012,A),-1.519)
    side_table(s,.673,-2.412,A,.307,.31)
    # Low seat, beside the open steel and glass door to the terrace.
    footstool(s,(.301,-5.914,A+.017),.676,.572,"ticking",-.122)
    finish(s,"living-tables",root,display_layer="main")

# Assembly: living_still_life
def living_still_life(root):
    furnishings()
    s=skin()
    v=-3.739
    z=A+.436
    r=[197]
    pottery(s,(v,-1.445,z),"glaze",.927,2)
    bouquet(s,v,-1.445,z,r,"petal",.99,42)
    pottery(s,(-3.731,-.801,z),"ivory",1.323,3)
    pottery(s,(-3.053,-.638,A+.466),"tile",.644,0)
    pottery(s,(-3.493,-1.441,z),"brass",.381,3)
    pottery(s,(-4.053,-2.342,A+.465),"brass",.789,3)
    for i in range(3):
        box(s,"vellum",(-3.775,-1.876,z+.012+i*.023),(.198,.124,.024),.274,.002)
        box(s,"indigo" if i==1 else "oak",(-3.775,-1.876,z+.023+i*.023),(.205,.13,.004),.274,.0008)
    box(s,"brass",(-3.734,-1.851,z+.128),(.149,.009,.116),.278,.003,-.176)
    box(s,"cream",(-3.729,-1.862,z+.128),(.134,.005,.101),.278,.001,-.176)
    # Rough log with a polished brass drinks tray.
    x,y=-3.125,1.015
    rows=[]
    n=50
    for z0,v in ((.002,.919),(.029,.94),(.128,.922),(.262,.994),(.427,1.015),(.446,.997)):
        row=[]
        for i in range(n):
            a=tau*i/n
            f=1+.049*sin(4*a)+.018*cos(a*9)+sample(r,-.017,.019)
            row.append((x+v*.308*f*cos(a),y+v*.296*f*sin(a),A+z0))
        rows.append(row)
    loft(s,"bark",rows,smooth=False,caps=True)
    for j in range(42):
        edge=[row[j] for row in rows]
        taper(s,"endgrain" if j%3 else "cedar",edge,.009,.005,6)
    drum(s,"tarnish",.321,.442,.462,64,(x,y,A),.007)
    ring(s,"brass",.318,.466,.0051,64,8,(x,y,A))
    for i,(u,v,key,h) in enumerate([(.037,.127,"indigo",.314),(-.041,.068,"leafgreen",.3),
            (-.104,-.096,"amber",.226),(-.087,.169,"burnt",.294),
            (.036,-.087,"wine-cloth",.234),(-.167,.05,"verdigris",.312)]):
        carafe(s,x+u,y+v,A+.462,key,h)
    pottery(s,(x+.148,y-.087,A+.462),"brass",.973,0)
    for i in range(3):
        pottery(s,(x+.166-i*.054,y+.049+i*.073,A+.462),"smoked",.613,2)
    finish(s,"drinks-and-bouquets",root,display_layer="main")
    s=skin()
    pottery(s,(-2.014,-6.475,A+.387),"tarnish",1.148,1)
    bouquet(s,-2.014,-6.475,A+.471,r,"lavender",1.218,35)
    for j in range(9):
        x=-5.549
        y=-2.633+j*.341
        if j in (3,7): continue
        pottery(s,(x,y,A+.86),("tarnish","lapis","glaze","patinated")[j%4],sample(r,.41,.813),j%3)
    for y,key in ((-.637,"lapis"),(-.207,"plum")):
        pottery(s,(-5.754,y,A+1.622),key,.724,2)
    finish(s,"window-vessels",root,display_layer="main")

# Assembly: dining_table
def dining_table(root):
    furnishings()
    paint("flint","ccdfe2",.296,.094,.332)
    s=skin()
    for side in (-1,1):
        y=side*.787
        for x in (-.186,0,.186):
            timber(s,"heartwood",x-.016,y-.107,.031,x+.016,y+.112,.716)
        timber(s,"stile",-.224,y-.109,.054,.224,y+.116,.082,1)
        timber(s,"ebony",-.223,y-.123,.645,.222,y+.123,.687)
    # Canvas-covered table on a central slatted trestle.
    slab(s,"heartwood",-.471,-1.136,.471,1.131,.685,.731,.004,.009)
    slab(s,"charcoal",-.464,-1.137,.464,1.139,.681,.743,.006,.009)
    r=[53]
    for j in range(28):
        x=.021+(j-14)*.031
        rect(s,"carbon-paper",x-.00021,-1.132,.7427,x+.00019,1.136,.74319)
    for i in (-1,1):
        for v in (-.697,.367):
            a=len(s["v"])
            setting(s,0,0,0)
            move_skin(s,(.263*i,v,.743),pi if i==1 else 0,0,a)
    pottery(s,(0,.936,.743),"glaze",1.031,1)
    bouquet(s,0,.936,.807,r,"anther",.883,36)
    finish(s,"dining-service",root,(-1.191,4.521,A),display_layer="main")
    s=skin()
    chair(s)
    cat=node("breakfast-chairs",root,display_layer="main")
    base=finish(s,"dining-chair",cat,(-1.78,3.866,A),pi/2)
    for x,y,a in ((-1.823,4.95,1.513),(-.592,3.816,-1.53),(-.584,4.978,-1.655)):
        repeat(base,cat,(x,y,A),a)

# Assembly: sideboard
def sideboard(root):
    furnishings()
    s=skin()
    x0=-4.362
    x1=-1.68
    for j in range(8):
        x=x0+.101+.351*j
        timber(s,"heartwood",x,6.514,A+.003,x+.027,7.091,A+.151)
    for z in (.124,.676,.957,1.141,1.531):
        timber(s,"heartwood",x0,6.516,A+z,x1,7.062,A+z+.037,1)
    rect(s,"ebonised",x0,7.015,A+.128,x1,7.064,A+1.571)
    for i in range(3):
        y=6.506
        z=A+1.141
        x=x0+(x1-x0)*i/3+.005
        timber(s,"veneer",x,y,z,x+.884,y+.048,z+.444,1)
        rod(s,"brass",(x+.085,y,z+.188),(x+.085,y-.023,z+.188),.008,12)
        for j in range(3):
            u=x+.298*j
            timber(s,"walnut" if (j+i)%2 else "stile",u,y,A+.143,u+.294,y+.049,A+.684)
            rect(s,"heartwood",u+.036,y-.002,A+.149,u+.056,y+.001,A+.676)
    # Deep, nearly semicircular shelves return around the west edge of the
    # stone pier in front of the dining table.
    for z in (A+1.734,A+1.932,A+2.131):
        slab(s,"veneer",-1.829,5.457,-.937,6.01,z-.034,z,.006,.266)
    for z in (.942,1.196,1.481,1.754):
        timber(s,"heartwood",-.735,5.444,A+z-.032,1.717,5.927,A+z,1)
        for x in (-.395,.487,1.309):
            rect(s,"ebony",x-.013,5.502,A+z-.049,x+.017,5.924,A+z-.031)
    rect(s,"stile",-.746,5.377,A+.112,1.096,5.914,A+.717,.008)
    rect(s,"ebony",-.65,5.448,A+.003,1.041,5.925,A+.123,.006)
    timber(s,"veneer",-.743,5.368,A+.698,1.136,5.9,A+.73,1)
    for j in range(3):
        x=-.731+.603*j
        timber(s,"veneer",x,5.364,A+.142,x+.6,5.398,A+.683,1)
    finish(s,"cantilever-sideboard",root,display_layer="main")
    s=skin()
    for j in range(6):
        x=-4.086+j*.39
        china(s,x,6.817,A+.714,.105+(j%3-1)*.006,j)
        pottery(s,(x+.041,6.716,A+.995),"tarnish" if j%2==1 else "glaze",.668,0)
    for j,z in enumerate((1.734,1.932,2.131)):
        for k in range(3):
            pottery(s,(-1.645+.224*k,5.63,A+z),"porcelain",.359,6)
    for i,(x,z,key,g,j) in enumerate([(-.337,1.197,"tile",1.12,4),(.158,1.482,"shell",1.24,4),
        (.968,1.482,"leafgreen",.912,2),(-.276,1.754,"brass-trim",1.16,1),(.96,1.754,"tarnish",1.04,1),
        (-.392,.942,"copper",.872,1),(-2.112,1.589,"leafgreen",.644,0)]):
        pottery(s,(x,5.692 if i!=6 else 6.674,A+z),key,g,j)
    for i in (-1,1):
        # A matched pair of small animal figurines.
        x=.52+i*.14
        z=A+1.197
        oval(s,"brass-trim",(x,5.631,z+.077),(.076,.032,.046),16,9)
        for u in (-.042,.043):
            for v in (-.023,.019):
                taper(s,"amber",[(x+u,5.633+v,z+.075),(x+1.24*u,5.636+v,z)],.012,.007,7)
        taper(s,"brass-trim",[(x-.051*i,5.634,z+.082),(x-.085*i,5.631,z+.134)],.032,.02,11)
        oval(s,"brass-trim",(x-.092*i,5.631,z+.139),(.041,.026,.028))
        for u in (-1,1): taper(s,"copper",[(x-.077*i,5.631+.014*u,z+.145),(x-.064*i,5.635+.021*u,z+.184)],.01,.002,7)
    finish(s,"display-porcelain",root,display_layer="main")

# Assembly: kitchen
def kitchen(root):
    furnishings()
    paint("yellow-enamel","edcb9c",.042,.191)
    paint("butter","e6ca8e",.256,.231)
    paint("formica","e0b873",.045,.321)
    paint("tin","6a6866",.802,.263)
    s=skin()
    # Narrow quarry tiles in the kitchen. The colour and worn joints are
    # estimated from interior photographs, not a surveyed floor finish.
    for j in range(21):
        y=3.788+j*.222
        for i in range(15):
            x=-8.483+.219*i
            rect(s,"tile" if (i+j*37)%5 else "rust",x,y,.003,x+.216,y+.219,.022,.0017)
    rect(s,"heartwood",-8.486,4.074,.022,-7.802,7.473,.146)
    rect(s,"yellow-enamel",-8.459,4.036,.132,-7.766,7.497,.672)
    rect(s,"yellow-enamel",-8.495,4.043,.665,-8.344,7.528,1.438,.009)
    for i in range(6):
        y=4.044+.574*i
        for j in range(2):
            z=.129 if j==0 else .614
            u=.611 if j==0 else .846
            rect(s,"yellow-enamel",-7.772,y,z,-7.727,y+.571,u,.008)
            v=y+(.29 if j==1 else .471 if i%2==0 else .099)
            rod(s,"chrome",(-7.731,v,u-.049),(-7.704,v,u-.049),.0073,10)
            tube(s,"chrome",[(-7.701+.031*cos(a),v+.041*sin(a),u-.048+.01*sin(a))
                  for a in circle(0,tau,19)],.0043,7)
    def counter(x,y,u,v):
        rect(s,"formica",x,y,.851,u,v,.902,.0036)
    for a,b in ((4.022,5.153),(5.693,5.73),(6.27,7.549)):
        counter(-8.459,a,-7.706,b)
    for a,b in ((5.15,5.696),(5.727,6.274)):
        counter(-8.477,a,-8.189,b)
        counter(-7.799,a,-7.706,b)
    for i in range(2):
        yy=5.423+.577*i
        def rim(w,d,level,r):
            path=[]
            for j in range(4):
                a=w if j in (0,3) else -w
                b=d if j<2 else -d
                for t in circle(pi*j/2,pi*(j+1)/2,8):
                    path.append((-7.994+a+r*cos(t),yy+b+r*sin(t),level))
            return path[::-1]
        levels=[rim(.151,.227,.898,.069),rim(.151,.227,.906,.068),rim(.151,.227,.909,.054),
                rim(.148,.224,.889,.045),rim(.141,.217,.735,.041),rim(.131,.207,.702,.041)]
        loft(s,"tin",levels)
        solid(s,"steel",levels[-1][::-1])
        tube(s,"chrome",levels[1]+levels[1][:1],.0037,8,False)
        drum(s,"heat",.054,.7,.705,34,(-7.995,yy,0),.002)
        ring(s,"rim",.047,.705,.003,29,7,(-7.995,yy,0))
        for j in range(13):
            a=j*tau/13
            drum(s,"steel",.0043,.704,.707,8,(-7.995+.03*sin(a),yy+.03*cos(a),0))
        if not i:
            for j in range(14):
                u=yy-.208+.032*j
                tube(s,"butter",[(-8.142,u,.831),(-8.142,u,.762),(-7.852,u,.762),(-7.852,u,.831)],.0026,6)
            for x in (-8.141,-7.852):
                rod(s,"chrome",(x,yy-.209,.828),(x,yy+.209,.828),.003,7)
    rect(s,"chrome",-7.708,4.021,.844,-7.69,7.551,.904,.006)
    rect(s,"tarnish",-8.349,4.029,.898,-8.329,7.518,.912,.005)
    # Wall-mounted mixer, two separate handles, short cranked spout.
    for y in (5.553,5.862):
        rod(s,"chrome",(-8.376,y,1.064),(-8.318,y,1.064),.035,22)
        rod(s,"chrome",(-8.335,y,1.063),(-8.234,y,1.063),.016,14)
        oval(s,"chrome",(-8.223,y,1.066),(.023,.022,.028))
        rod(s,"chrome",(-8.22,y,1.067),(-8.218,y,1.117),.012,12)
        oval(s,"chrome",(-8.218,y,1.114),(.021,.034,.012))
    rod(s,"steel",(-8.235,5.545,1.063),(-8.235,5.874,1.063),.014,16)
    tube(s,"chrome",curve([(-8.237,5.709,1.061),(-8.212,5.712,1.136),
         (-8.09,5.68,1.139),(-8.049,5.64,1.121),(-8.042,5.633,1.095)],5),.0115,14)
    drum(s,"steel",.015,1.08,1.101,21,(-8.042,5.633,0))
    # Sliding cupboard doors, two shelves visible between the leaves.
    for z in (1.299,1.647,1.939):
        rect(s,"butter",-8.465,4.067,z,-8.109,7.535,z+.023,.003)
    rect(s,"butter",-8.384,4.062,1.289,-8.351,7.549,1.96)
    for y in (4.092,5.136,5.726,6.38,7.501):
        rect(s,"butter",-8.469,y-.011,1.31,-8.093,y+.011,1.956)
    rect(s,"yellow-enamel",-8.471,4.077,1.921,-8.069,7.541,2.021,.007)
    for i,(a,b) in enumerate(((4.072,4.572),(4.526,5.159),(5.134,5.759),(6.363,6.778),(6.767,7.5))):
        x=-8.09+(i%2)*.026
        rect(s,"yellow-enamel",x-.027,a,1.305,x,b,1.935,.004)
        v=b-.061 if i%2==0 else a+.054
        for h in (1.344,1.897):
            rod(s,"steel",(x,v,h),(x+.005,v,h),.0045,7)
        pipe(s,"chrome",[(x,v-.036,1.45),(x+.025,v-.036,1.45),(x+.025,v+.036,1.45),
             (x,v+.036,1.45)],.005,9)
    for j in range(2):
        z=1.324+.346*j
        for i in range(2):
            pottery(s,(-8.223,5.826+.119*i,z),"porcelain" if j else "smoked",.741,6 if j else 2)
        for k in range(4):
            pottery(s,(-8.269,6.15,z+.018*k),"ivory",.987,3)
        pottery(s,(-8.302,6.295,z),"porcelain",.618,2)
    # Breadbox, rolled enamel cover and front pull.
    slab(s,"butter",-8.331,4.252,-8.044,4.738,.902,1.171,.031,.04)
    rect(s,"yellow-enamel",-8.056,4.259,.921,-8.029,4.719,1.15,.011)
    rod(s,"chrome",(-8.027,4.441,1.108),(-8.012,4.537,1.108),.012,12)
    finish(s,"kitchen-sink",root,(0,0,A),display_layer="main")

# Assembly: library_corner
def library_corner(root):
    furnishings()
    s=skin()
    # Red shelf fronts, freestanding desk set immediately against the
    # short end of the stone pier, books below the opening casements.
    writing_desk(s,2.228,-2.075,A,1.477,1.306,pi)
    footstool(s,(2.243,-1.101,A),.526,.446,"linen",.09)
    footstool(s,(1.198,-2.044,A),.426,.519,"ticking",-.024)
    r=[56]
    pottery(s,(1.748,-2.145,A+.764),"celadon",1.731,2)
    for j in range(4):
        spill(s,r,1.732+j*.026,-2.13,A+1,False,radius=.332,n=14)
    for j in range(3):
        h=A+.092+j*.326
        timber(s,"walnut",2.799,-3.33,h,5.741,-2.998,h+.033,-1)
        for i in range(5):
            x=2.842+i*.695
            if j<2: timber(s,"stile",x,-3.33,h+.025,x+.023,-3.005,h+.327)
            if i==4: continue
            if j==2:
                if i in (2,3): pottery(s,(x+.148,-3.153,h+.033),"brass",1,i-1)
                continue
            first=len(s["v"])
            library(s,478+j*248+i,0,0,0,.638,.26)
            move_skin(s,(x+.67,-3.069,h+.033),pi,0,first)
    for x in (5.006,5.287):
        drum(s,"brass",.068,.746,.76,23,(x,-3.158,A))
        drum(s,"tarnish",.011,.758,.858,15,(x,-3.158,A))
        oval(s,"copper" if x>5.2 else "brass",(x,-3.158,A+.935),(.093,.093,.093),23,12)
        ring(s,"tarnish",.107,0,.0057,25,6,(x,-3.158,A+.935))
    finish(s,"hatch-books",root,display_layer="main")
    s=skin()
    for j,z in enumerate((.125,.43,.735)):
        timber(s,"heartwood",5.322,-.054,A+z,5.858,2.956,A+z+.031,-2)
        for i in range(5):
            y=.127+i*.675
            if j<2: timber(s,"stile",5.36,y,A+z+.01,5.807,y+.024,A+z+.326)
            if i<4 and j<2:
                a=len(s["v"])
                library(s,1961+j*261+i,0,0,0,.634,.243)
                move_skin(s,(5.378,y+.661,A+z+.031),-pi/2,0,a)
    for j in range(8):
        y=.239+j*.357
        pottery(s,(5.452,y,A+.766),("leafgreen","amber","lapis","glaze")[j%4],.935,j%3)
    finish(s,"east-books",root,display_layer="main")
    s=skin()
    # A small bird silhouette visible against the high window.
    oval(s,"carbon-satin",( -2.922,6.731,1.817),(.151,.067,.079),21,14)
    taper(s,"carbon-satin",[(-2.819,6.728,1.858),(-2.786,6.724,1.912),(-2.763,6.721,1.997)],.071,.022,13)
    oval(s,"carbon-satin",(-2.748,6.737,2.005),(.038,.036,.054))
    taper(s,"copper",[(-2.734,6.739,2.012),(-2.671,6.739,2.019)],.017,.001,8)
    for i in range(8):
        arc=curve([(-3.012,6.724,1.842),(-3.146,6.731+.009*i,1.973-.023*i),
                  (-3.247,6.712+.014*i,1.817-.013*i)],6)
        taper(s,"carbon-satin",arc,.026,.003,7)
    drum(s,"tarnish",.011,1.589,1.783,11,(-2.893,6.716,0))
    slab(s,"tarnish",-2.999,6.648,-2.795,6.787,1.586,1.604,.004,.011)
    pottery(s,(-3.813,6.736,1.585),"porcelain",1.464,2)
    spill(s,r,-3.821,6.761,1.761,False,radius=.244,n=28)
    for x in (-2.823,-3.206):
        pottery(s,(x,6.716,.715),"patinated",1.013,0)
    finish(s,"sideboard-bird",root,(0,0,A),display_layer="main")

# Assembly: kitchen_range
def kitchen_range(root):
    furnishings()
    s=skin()
    # Opposite the sink bank are the range, icebox and short landing.
    slab(s,"yellow-enamel",-5.904,3.872,-5.171,4.773,.031,.901,.025,.048)
    rect(s,"tin",-5.91,3.898,.883,-5.176,4.747,.921,.004)
    for a in range(4):
        x=-5.734+a%2*.354
        y=4.096+a//2*.454
        drum(s,"tray-iron",.149,.918,.929,27,(x,y,0),.003)
        for j in range(5):
            ring(s,"steel",.031+j*.024,.93,.005,23,6,(x,y,0))
        v=3.983+.221*a
        rod(s,"chrome",(-5.96,v,.813),(-5.9,v,.813),.025,16)
        rod(s,"ivory",(-5.965,v,.813),(-5.925,v,.813),.02,13)
    for z in (.176,.526):
        rect(s,"butter",-5.923,3.927,z,-5.879,4.718,z+.242,.017)
        pipe(s,"chrome",[(-5.918,4.073,z+.211),(-5.958,4.073,z+.211),
              (-5.958,4.571,z+.211),(-5.918,4.571,z+.211)],.009,10)
    slab(s,"butter",-5.772,5.657,-5.172,6.44,.037,1.759,.062,.056)
    for z,h in ((.124,1.236),(1.247,1.671)):
        slab(s,"yellow-enamel",-5.821,5.703,-5.69,6.418,z,h,.038,.074)
        rect(s,"chrome",-5.849,5.781,h-.16,-5.822,5.985,h-.131,.007)
    rect(s,"yellow-enamel",-7.421,7.935,.003,-5.172,8.623,.88,.013)
    rect(s,"formica",-7.435,7.923,.875,-5.167,8.624,.913,.013)
    for i in range(6):
        x=-7.402+.371*i
        rect(s,"yellow-enamel",x,7.903,.135,x+.368,7.951,.856,.006)
        rod(s,"chrome",(x+.174,7.905,.701),(x+.174,7.877,.701),.013,13)
    ledgestone(s,-7.302,8.488,-4.852,8.986,.018,2.304,1193)
    steel_window(s,(-7.238,8.533,-8.485,8.533),.047,2.273,1,(.602,1.713),(0,))
    door(s,-8.765,7.437,0,.965,2.042,pi/2,0,False)
    # The separate service room is below the west terrace.
    divan(s,(-11.181,7.984,.002),2.139,0,4)
    side_table(s,-9.69,8.026,.006,.532,.571)
    finish(s,"kitchen-and-pantry",root,(0,0,A),display_layer="main")

# Assembly: entry_hall
def entry_hall(root):
    furnishings()
    s=skin()
    # From the loggia an inset glass door opens between the pool wall
    # and the cloak room. Keep its transom below the stair soffit.
    steel_window(s,(6.038,3.535,6.038,5.205),.046,2.266,(.277,1.349),(),(1,))
    for h in (.763,1.145):
        rod(s,"brass",(6.064,4.764,h),(6.171,4.764,h),.013,16)
    rod(s,"brass",(6.159,4.764,.742),(6.159,4.764,1.16),.016,21)
    box(s,"umber",(5.415,4.228,.012),(.968,1.184,.013),0,.004)
    # The coat screen and a low bench in its shadow.
    timber(s,"walnut",2.118,4.683,.015,4.249,4.789,2.27,1)
    timber(s,"walnut",4.173,4.756,.007,4.392,5.966,2.265)
    timber(s,"heartwood",4.385,5.559,.071,5.791,6.048,2.191,1)
    timber(s,"veneer",4.385,5.504,1.834,5.809,5.581,1.877)
    for j in range(7):
        x=4.443+.193*j
        rod(s,"brass",(x,5.461,1.645),(x,5.578,1.645),.009,10)
        oval(s,"brass",(x,5.449,1.642),(.024,.023,.028),12,8)
    timber(s,"heartwood",2.214,4.224,.016,3.827,4.686,.378,1)
    cushion(s,"wine-cloth",(3.011,4.443,.402),1.609,.428,.08,0,0,True,"plum")
    for z in (.871,1.473,1.681):
        timber(s,"walnut",2.312,4.428,z,3.816,4.721,z+.026,1)
    for i in range(7):
        pottery(s,(2.433+i*.208,4.568,1.714),"lapis" if i%2 else "porcelain",.837,i%4)
    # Narrow vertical sliding door into the upper run. The mirrored
    # steel angle at its foot is an actual sill, on the entry datum.
    door(s,4.416,4.917,.007,.886,1.923,0,.021,True,"heartwood")
    finish(s,"entry-coat-room",root,(0,0,A),display_layer="main")

# Assembly: internal_stairs
def internal_stairs(root):
    furnishings()
    s=skin()
    inside_stair(s,1.046,4.865,4.798,5.915,A,B,16,5416)
    low_rail(s,[(2.044,4.746),(2.973,4.746),(3.893,4.746),(4.887,4.746)],B)
    # Return of the rail at the threshold. Independent earth and leaves.
    slab(s,"red",4.446,4.645,4.963,4.871,B+.811,B+.866,.01,.021)
    slab(s,"heartwood",4.461,4.67,4.944,4.844,B+.861,B+.985,.009,.022)
    rect(s,"earth",4.47,4.679,B+.98,4.931,4.833,B+.991,.002)
    r=[487]
    for i in range(5):
        x=4.495+i*.095
        spill(s,r,x,4.752,B+.984,False,radius=.159,n=11)
        for j in range(2):
            z=B+.987
            t=sample(r,.21,.54)
            y=4.767+j*.033
            ar=curve([(x,4.745,z),(x-.039,4.851,z+.038),(x-.051,4.915,z-.083),
                      (x-.086,4.94,z-t*.717),(x-.118,4.953,z-t)],4)
            taper(s,"stalk",ar,.003,.001,5)
            for k in range(6,16,2):
                branch_leaf(s,ar[k],(k/2%2)*pi,.223,.026,.092,
                          "wax-leaf"+str(k//2%4),-.784)
    finish(s,"hall-stair",root,display_layer="main")
    s=skin()
    # Separate upper flight occupies a slot farther north. Its head
    # opens into the small book gallery facing the south terrace doors.
    inside_stair(s,1.684,-1.712,6.557,7.493,B,C,13,483,False)
    rect(s,"cream",-1.814,7.49,B-.041,1.245,7.599,ROOF-.219,.007)
    for z in (-.306,.083,.486,.879,1.296):
        timber(s,"walnut",-1.798,7.274,C+z,1.106,7.571,C+z+.027,1)
    for j in range(4):
        library(s,392+j*41,-1.769,7.305,C+(-.277,.113,.516,.907)[j],2.661,.274)
    for x in (-1.754,-.898,-.032,.859):
        rect(s,"heartwood",x-.009,7.268,C-.299,x+.009,7.568,C+1.319)
    ledgestone(s,-1.79,6.029,-.373,6.524,C-.071,C+.842,5233,"senw",.795)
    for i in range(2):
        pottery(s,(-1.61+i*.85,7.397,C+1.325),"amber",.631,3)
    rect(s,"cream",-2.906,7.49,B-.041,-1.619,7.602,ROOF-.216,.007)
    finish(s,"library-stair",root,display_layer="second")
    s=skin()
    # A narrow handwoven textile over the stone at the stair head.
    path=curve([(6.637,.517),(6.63,.847),(6.531,.882),(6.349,.888),(6.166,.881),
                (5.961,.876),(5.885,.815),(5.862,.422),(5.844,.238)],6)
    strips=[]
    for j in range(56):
        x=-1.718+j*.022
        strips.append([(x+.011*sin(5*y),y+.013*cos(11*z+j*.47),z+.011*cos(16*y+j*.487)) for y,z in path])
    for j in range(55): loft(s,("wool","wool","woven","wool","umber")[j%5],strips[j:j+2],False)
    for j,line in enumerate(strips):
        p=line[-1]
        rod(s,"wool",p,(p[0]+.009,p[1]-.005,p[2]-.043),.0028,5)
    # A small cast animal on the end of the half wall.
    oval(s,"cast-high",(-1.368,6.153,.993),(.096,.047,.052))
    for u in (-.067,.063):
        for v in (-.031,.028):
            taper(s,"cast-edge",[(-1.369+u,6.153+v,.981),(-1.368+1.09*u,6.153+v,.892)],.014,.009,8)
    oval(s,"cast-edge",(-1.266,6.139,1.058),(.042,.037,.041))
    tube(s,"cast-high",curve([(-1.316,6.141,1.007),(-1.251,6.129,1.082),(-1.224,6.146,1.074)],4),.024,8)
    finish(s,"stair-throw",root,(0,0,C),display_layer="third")

# Assembly: serrated_stair
def serrated_stair(root):
    # HABS PA-5346, photograph 77. The step in the upper edge of the
    # white guard aligns with each riser. The low end curls to the left.
    s=skin()
    h=(C-WEST)/11
    r=(9.007-6.247)/10
    a,b=-10.443,-9.308
    rr=[3885]
    for j in range(11):
        y=9.007-j*r
        z=WEST+(j+1)*h
        floor=z-.286 if j>=3 else WEST-.296
        slab(s,"tray",a,y-r-.005,b,y,floor,z-.054,.019,.021)
        p=[(a+.02,y-r+.003),(b-.014,y-r+.003),(b-.017,y+.009)]
        for k in range(14):
            p.append((b-.024-(b-a-.069)*(k+1)/14,y+sample(rr,.005,.024)))
        flagshape(s,p,rr,z,.063,.003,"flag",.76)
        # The windward face masks the outer end of each tread.
        if j>=3:
            base=WEST-.086 if j==3 else z-.328
            slab(s,"wax",a-.084,y-r-.026,a+.058,y+.009,base,z+.733,.029,.044)
            slab(s,"wax",a-.075,y-r-.009,a+.056,y-.026,z-.26,z+.706,.009,.019)
    slab(s,"wax",-10.532,8.066,-10.369,8.483,WEST-.019,WEST+.74+4*h,.043,.076)
    # Deck and returned guard of the upper landing.
    slab(s,"tray",-10.523,4.686,-8.694,6.3,C-.237,C-.05,.037,.073)
    paving(s,-10.408,4.769,-8.847,6.277,C,416,.427)
    bent_edge(s,[(-10.442,6.334),(-10.442,4.712),(-9.203,4.712)],C-.231,C+.733,.161)
    # Tapered cheek between the upper apron and the floating flight.
    outline=[(6.018,C-.215),(6.642,C-.219),(6.686,C-.267),
             (6.896,C-.514),(6.896,C-.143),(6.143,C+.734),(6.018,C+.734)]
    loft(s,"tray",[[(x,y,z) for y,z in outline] for x in (-10.566,-10.489)],smooth=False,caps=True)
    rod(s,"wax",(-10.526,6.898,C-.145),(-10.526,6.142,C+.697),.04,16)
    # Short access to the lower door, two risers below the terrace.
    slab(s,"tray",-10.542,4.668,-9.014,6.276,WEST-.687,B-.044,.021,.026)
    finish(s,"dressing-terrace-stair",root,display_layer="second")
    s=skin()
    # A pair of stone block returns give shade to the glazed corner.
    ledgestone(s,-9.237,5.25,-8.827,5.437,WEST-.017,C-.19,3714)
    ledgestone(s,-9.352,5.946,-8.734,6.253,C-.24,C+.071,371)
    finish(s,"stair-returns",root,display_layer="second")

# Assembly: telephone_room
def telephone_room(root):
    furnishings()
    s=skin()
    # Two sheets meet directly on the outer corner. The thin butt joint
    # keeps the view clear almost all the way to the back of the pier.
    for x,y,u,v in [(-12.551,6.221,-9.069,6.221),(-12.551,7.301,-12.551,6.221)]:
        beam(s,"red",(x,y,.883),(u,v,.883),.06,.042)
        beam(s,"red",(x,y,2.262),(u,v,2.262),.06,.045)
        for a,b in ((x,y),(u,v)):
            size=.006 if a==-12.551 and b==6.221 else .031
            rect(s,"putty",a-size,b-size,.882,a+size,b+size,2.263)
        solid(s,"creek-glass",[(x,y,.893),(u,v,.893),(u,v,2.253),(x,y,2.253)])
        beam(s,"undercoat",(x,y,.434),(u,v,.434),.186,.873)
    rect(s,"red",-10.561,6.191,.872,-10.522,6.259,2.28,.002)
    rect(s,"heartwood",-12.573,6.127,.832,-9.097,6.368,.876,.003)
    rect(s,"heartwood",-12.644,6.14,.828,-12.413,7.348,.872,.003)
    # Timber corner bench does not extend over the telephone stand.
    for j,(x,y,d,n) in enumerate([(-9.593,6.569,.573,4),(-12.111,6.805,.521,2)]):
        k=len(s["v"])
        for i in range(n):
            a=i*d
            for u in (-.184,.184):
                timber(s,"walnut",a+.089,u-.026,.129,a+d-.071,u+.025,.306)
            timber(s,"veneer",a+.013,-.241,.281,a+d-.006,.243,.343,1)
            timber(s,"heartwood",a+.04,-.221,.106,a+.088,.185,.294)
            cushion(s,"woven",(a+d/2,-.006,.384),d-.018,.469,.116,.009,0,True,"wool")
            timber(s,"stile",a+.067,.19,.282,a+.105,.228,.846)
        for i in range(4):
            z=.53+i*.071
            timber(s,"veneer",-.036,.157,z,n*d+.037,.199,z+.069,1)
        move_skin(s,(x,y,0),pi/2 if j else pi,0,k)
    finish(s,"corner-bench",root,(0,0,A),display_layer="main")
    s=skin()
    x,y=-12.164,6.592
    side_table(s,x,y,.004,.424,.402)
    handset=len(s["v"])
    # Bakelite receiver, round dial and the partly uncoiled cable.
    slab(s,"ebony",-.124,-.097,.124,.109,.002,.049,.017,.036)
    box(s,"carbon-satin",(0,0,.078),(.208,.187,.103),0,.021,.316)
    base=len(s["v"])
    drum(s,"carbon",.068,0,.012,31,bevel=.002)
    ring(s,"tarnish",.057,.011,.003,32,7)
    drum(s,"ivory",.023,.012,.014,27)
    for i in range(10):
        a=-i*.557
        drum(s,"steel",.0085,.012,.0135,9,radial(a,.046,0))
        drum(s,"carbon",.006,.012,.014,8,radial(a,.046,0))
    move_skin(s,(0,-.035,.132),0,.317,base)
    for sign in (-1,1):
        drum(s,"carbon",.039,.121,.163,23,(sign*.096,.062,0),.006)
        rod(s,"ebony",(sign*.095,.066,.099),(sign*.095,.066,.173),.017,11)
    tube(s,"carbon",curve([(-.095,.061,.155),(-.084,.066,.188),
         (-.046,.065,.193),(.046,.066,.193),(.084,.066,.188),(.096,.061,.155)],6),.018,11)
    path=[]
    for j in range(179):
        t=j/178
        path.append((.097+.179*t+.006*sin(193*t),.065+.131*t+.007*cos(193*t),.142-.33*t))
    tube(s,"carbon",path,.0018,6)
    move_skin(s,(x,y,.452),1.998,0,handset)
    # The receiver and its plinth have different origins.
    finish(s,"corner-telephone",root,(0,0,A),display_layer="main")

# Assembly: dressing_room
def dressing_room(root):
    furnishings()
    s=skin()
    # Chimney facing the glass on two levels. One wide sash and a
    # slimmer return can be seen through the opening above the chair.
    ledgestone(s,-6.359,2.982,-5.649,4.59,B+1.169,C_BEAM+.011,2186,"senw",.792)
    ledgestone(s,-6.237,2.982,-5.604,3.535,B-.019,B+1.172,2114,"senw",.831)
    ledgestone(s,-6.012,4.484,-5.287,4.861,B-.019,C_BEAM+.008,1935)
    ledgestone(s,-5.881,4.82,-5.496,4.939,B-.024,C_BEAM+.006,973)
    ledgestone(s,-5.877,3.431,-5.59,4.634,B-.036,B+1.196,1155)
    # Dressing-room entrance, open to the gallery at the corner pier.
    rect(s,"soot",-5.924,3.53,B+.019,-5.885,4.489,B+1.141)
    rect(s,"soot",-6.33,3.525,B+1.145,-5.893,4.498,B+1.167)
    fireside(s,-6.082,4.025,B+.006,.885,-pi/2)
    finish(s,"dressing-fireplace",root,display_layer="second")
    s=skin()
    butterfly(s,(-6.697,3.806,B+.007),-2.271)
    for y in (4.464,5.204):
        timber(s,"endgrain",-8.424,y,B+.031,-7.961,y+.033,B+.693)
    timber(s,"walnut",-8.481,4.21,B+.651,-7.826,5.368,B+.694,2)
    for j in range(3):
        box(s,"vellum" if j else "ebony",(-7.996,4.933,B+.7+.008*j),(.211,.307,.009),-.047,.001)
    for j in range(2):
        drum(s,"lapis",.029,B+.704,B+.761,19,(-8.124,4.551+.108*j,0),.004)
    finish(s,"butterfly-and-ledger",root,display_layer="second")
    s=skin()
    cosy_bed(s,(-6.516,6.485,B+.006),1.338,2.142,-pi/2,"charcoal")
    side_table(s,-5.603,7.918,B+.01,.536,.49)
    desk_lamp(s,-5.653,7.93,B+.458,pi/2)
    # Low storage and open drawers under the horizontal strip of glazing.
    for j in range(8):
        x=-8.4+j*.407
        rect(s,"stile",x,8.137,B+.086,x+.408,8.621,B+.611)
        for u in range(4):
            z=B+.099+u*.127
            timber(s,"walnut",x+.003,8.116,z,x+.407,8.151,z+.121,1)
            rod(s,"brass",(x+.319,8.119,z+.064),(x+.319,8.095,z+.064),.006,9)
    timber(s,"veneer",-8.421,8.09,B+.61,-5.101,8.641,B+.652,1)
    for x in (-7.824,-6.779,-6.555):
        pottery(s,(x,8.343,B+.652),"porcelain" if x< -7 else "glaze",.912,1)
    finish(s,"dressing-room-bed",root,display_layer="second")

# Assembly: bedroom_study
def bedroom_study(root):
    furnishings()
    s=skin()
    rect(s,"sunny",2.631,-1.163,-.01,2.792,3.952,2.071,.009)
    rect(s,"sunny",2.759,2.921,0,3.126,3.024,2.083,.006)
    rect(s,"sunny",3.103,2.932,1.983,5.72,3.026,2.074,.006)
    rect(s,"cream",3.873,2.949,0,5.721,3.161,2.061,.006)
    door(s,3.099,2.994,0,.796,2,0,-1.427)
    wood_wardrobe(s,5.605,3.713,.002,1.714,.683,2.064,4,pi)
    timber(s,"walnut",2.787,-1.075,.007,2.819,2.973,.097,2)
    rect(s,"cream",2.142,-1.223,.005,2.737,-.612,.709)
    rect(s,"cream",2.111,-1.178,.682,2.248,-.618,2.068,.006)
    # End bay of the front sash down to the parapet, separate from
    # the jamb of the glazed door to the long outside terrace.
    steel_window(s,(5.919,-1.117,5.919,-.554),.04,2.057,1,(),(0,))
    rect(s,"red",5.682,-1.173,.02,5.914,-1.128,2.068,.005)
    slat_blind(s,2.797,5.639,-1.021,.708,2.055,(2.942,3.242,3.949,4.63,5.42),29,.233)
    finish(s,"guest-room-and-blinds",root,(0,0,B),display_layer="second")
    s=skin()
    # Wall desk: two curved side plates, louvred convector and a
    # continuous shelf above the cabinet and the lower bookcase.
    for y in (-.893,.439):
        timber(s,"veneer",2.791,y-.018,.074,3.647,y+.017,.721,2)
        timber(s,"heartwood",2.811,y-.019,.324,3.649,y+.019,.329)
        timber(s,"stile",2.853,y-.032,.013,3.09,y+.033,.078)
    timber(s,"walnut",2.797,-.906,.116,2.917,.429,.697)
    timber(s,"veneer",3.006,-.928,.712,3.664,.464,.747,2,.006)
    for j in range(7):
        x=2.805+j*.03
        timber(s,"stile",x,-.907,.71,x+.019,.447,.748)
    for y in (-.894,.435):
        for z in (.311,.617,.718):
            rod(s,"brass-trim",(3.641,y,z),(3.668,y,z),.0066,12)
    timber(s,"heartwood",2.785,-.913,1.199,3.026,2.116,1.22,2)
    timber(s,"veneer",2.786,.452,.718,3.058,2.108,.748,2)
    k=len(s["v"])
    library(s,1764,0,0,0,.832,.219)
    move_skin(s,(3.028,.858,.748),pi/2,0,k)
    for j in range(9):
        box(s,"vellum" if j%3 else "ebony",(2.978,.621,.755+j*.013),
            (.248,.196,.013),.046*cos(j*.841),.002)
    for y in (.485,1.831):
        timber(s,"walnut",2.794,y,.055,2.826,y+.032,.724,2)
    rect(s,"burnt",2.797,1.234,.116,2.809,1.344,.177,.004)
    for y in (1.264,1.315):
        rod(s,"soot",(2.809,y,.146),(2.818,y,.146),.018,14)
    desk_lamp(s,3.133,-.144,.749,pi/2,True)
    barrel_chair(s,3.906,-.221,.006,pi*1.514)
    finish(s,"guest-writing-table",root,(0,0,B),display_layer="second")
    s=skin()
    # Mahogany picture frame and abstract marquetry on the plaster.
    timber(s,"heartwood",2.792,.111,1.359,2.821,.921,1.636)
    for u in (1.363,1.626):
        rect(s,"sapwood",2.816,.106,u,2.829,.928,u+.009,.002)
    for j in range(5):
        v=.123+j*.158
        rect(s,"ebony" if j%2 else "blackwalnut",2.821,v,1.374,2.826,v+.156,1.625)
        for b in range(4):
            u=v+.026+.031*b
            oval(s,"amber" if b%2 else "walnut",(2.826,u,1.481+.027*cos(2*j+b)),
                 (.0017,.011,.025+.051*abs(sin(j*6.1-2.78*b))),12,7)
    pottery(s,(2.898,.024,1.221),"indigo",.952,1)
    pottery(s,(3.364,-.522,.751),"porcelain",1.016,2)
    bouquet(s,3.364,-.522,.751,[2152],"anther",.94,16)
    pottery(s,(3.43,.342,.751),"glaze",.787,6)
    for x,y in ((3.364,-.522),(3.43,.342)):
        drum(s,"porcelain",.089,.749,.754,31,(x,y,0),.002)
    rect(s,"ebony",2.852,.954,1.221,2.957,1.051,1.266,.006)
    # Small silhouette carved in the round, with the arms folded.
    k=len(s["v"])
    clay_form(s,"cast-high",[(0,0,.001,0,0),(.013,.005,.008,.033,.016),
            (0,0,.043,.013,.012),(-.011,0,.117,.024,.021),
            (-.003,.005,.184,.026,.03),(.016,0,.228,.014,.011),
            (.01,0,.288,.029,.047),(.006,0,.316,.024,.035),
            (.013,0,.332,.014,.012),(.013,0,.382,.019,.024),
            (.009,0,.417,0,0)],24)
    for j in (-1,1):
        tube(s,"patinated",[(0,j*.038,.299),(.017,j*.039,.231),(.032,0,.204)],.007,9)
    for j in range(k,len(s["v"])):
        u,v,h=s["v"][j]
        s["v"][j]=(u,v,h*.877)
    move_skin(s,(2.903,1.012,1.266),1.94,0,k)
    rod(s,"tarnish",(2.929,-.565,1.226),(2.929,-.565,1.619),.004,11)
    drum(s,"brass",.059,1.221,1.228,26,(2.929,-.565,0),.002)
    oval(s,"glaze",(2.929,-.565,1.642),(.024,.027,.061),20,12)
    finish(s,"study-collection",root,(0,0,B),display_layer="second")

# Assembly: bedroom_fire
def bedroom_fire(root):
    furnishings()
    s=skin()
    # The cubicle and the double room are separated by two bathrooms.
    # Low cabinets sit on their own plinths, not on top of the bedding.
    for a,b,h in ((-4.53,-3.576,0),(-3.576,-2.664,1.987),(-2.664,1.844,0),(1.844,2.644,1.978)):
        rect(s,"cream",a,3.844,h,b,3.952,2.072,.009)
    door(s,-3.579,3.906,0,.926,2.012,0,-1.482)
    wood_wardrobe(s,-2.468,3.141,.002,2.416,.712,2.062,6)
    rect(s,"sunny",.006,.221,.003,.153,3.925,2.071,.008)
    rect(s,"sunny",.004,-.712,1.969,.149,.243,2.078,.007)
    door(s,.074,-.574,0,.795,1.991,pi/2,-.923)
    rect(s,"sunny",.052,-.71,0,.146,-.574,2.069)
    rect(s,"cream",-.399,1.174,.009,.039,3.158,.669,.008)
    timber(s,"veneer",-.389,1.152,.668,.048,3.209,.709,-2)
    # The vanity has its own exterior opening in the south return.
    rect(s,"sunny",.081,1.814,.004,2.735,1.94,2.066,.006)
    door(s,1.831,3.9,0,.801,2.004,0,-.748)
    # The room partition ends at the exterior sill.
    finish(s,"bedroom-panelling",root,(0,0,B),display_layer="second")
    s=skin()
    cosy_bed(s,(-1.426,2.118,.003),1.842,1.974,-pi/2,"wine-cloth")
    for y in (.807,):
        side_table(s,-.533,y,.009,.611,.354)
    desk_lamp(s,-.542,.759,.457,pi/2)
    timber(s,"walnut",-4.516,-.414,.746,-3.482,.682,.784,2)
    for y in (-.341,.537):
        timber(s,"stile",-4.449,y,.016,-3.554,y+.043,.761)
    pottery(s,(-4.18,-.17,.781),"amber",1,4)
    pottery(s,(-4.275,.123,.781),"lapis",1.064,1)
    for j in range(5):
        box(s,"vellum" if j%2 else "stile",(-3.763,.222,.796+j*.024),
            (.236,.273,.024),-.15,.002)
    footstool(s,(-3.777,1.194,.009),.489,.446,"wool",-.426)
    rect(s,"soot",-5.126,1.589,.003,-5.099,2.781,.981)
    rect(s,"soot",-5.134,1.619,.952,-4.576,2.771,.99)
    slab(s,"hearthstone",-5.121,1.557,-4.279,2.807,.004,.036,.006)
    fireside(s,-4.764,2.19,.037,1.083,pi/2)
    for i in range(4):
        rod(s,"tarnish",(-4.331+.022*i,2.671,.036),(-4.349+.021*i,2.581,.644),.005,10)
        oval(s,"brass",(-4.349+.021*i,2.581,.646),(.009,.009,.027),11,7)
    drum(s,"brass-trim",.112,.041,.057,26,(-4.297,2.618,0),.004)
    finish(s,"master-bedroom",root,(0,0,B),display_layer="second")

# Assembly: narrow_bedroom
def narrow_bedroom(root):
    furnishings()
    s=skin()
    cosy_bed(s,(4.618,1.664,.009),.878,1.946,-pi/2,"cerulean")
    side_table(s,5.291,.792,.009,.588,.479)
    desk_lamp(s,5.296,.802,.457,pi/2)
    timber(s,"walnut",3.938,2.807,.051,5.466,2.954,.728,1)
    for z in (.093,.375,.661):
        timber(s,"veneer",3.923,2.682,z,5.471,2.897,z+.029,1)
    for j in range(2):
        library(s,637+j,3.966,2.686,.128+j*.282,1.473,.227)
    pottery(s,(4.963,2.805,.689),"glaze",1.055,4)
    for i in range(3):
        china(s,4.387,2.801,.684+.009*i,.083)
    # A mirror on the outside of the hall wardrobe.
    timber(s,"stile",3.987,3.684,.538,4.997,3.714,1.829)
    rect(s,"tin",4.019,3.716,.57,4.966,3.718,1.794)
    finish(s,"east-guest-bed",root,(0,0,B),display_layer="second")

# Assembly: hall_baths
def hall_baths(root):
    furnishings()
    s=skin()
    # White porcelain, hardware and wall finishes are representative.
    # The positions of the two baths and the south basin follow plan 3.
    sink(s,1.301,-.498,.004,pi,False)
    wc(s,.673,1.821,.002,0)
    apron_bath(s,1.387,.783,.003,1.226,1.023)
    wood_wardrobe(s,.145,1.091,.004,.821,.334,1.681,2,-pi/2)
    slab(s,"veneer",.745,-.515,1.911,-.283,.712,.751,.004)
    apron_bath(s,.174,2.062,.003,.791,1.755)
    sink(s,2.638,2.931,.003,-pi/2)
    wc(s,2.639,2.261,.003,-pi/2)
    for x,y,z,ang in ((1.536,1.767,1.46,0),(.156,2.213,1.53,pi/2)):
        k=len(s["v"])
        rod(s,"chrome",(-.268,-.08,0),(.267,-.08,0),.009,13)
        for u in (-.256,.255): rod(s,"chrome",(u,-.079,0),(u,0,0),.011,11)
        rows=[]
        for u in circle(-.151,.15,23):
            rows.append([(u,.01*cos(58*u)-.081+h,z0+.007*cos(u*44)) for h,z0 in (
                (.019,-.281),(.018,-.16),(.011,0),(.002,.017),(-.012,.003),
                (-.019,-.107),(-.029,-.237),(-.023,-.374))])
        loft(s,"ticking",rows,False)
        move_skin(s,(x,y,0),ang,0,k)
    finish(s,"second-baths",root,(0,0,B),display_layer="second")

# Assembly: back_room
def back_room(root):
    furnishings()
    s=skin()
    # Shared masonry wall of the bureau and the rear dressing lobby.
    ledgestone(s,-5.154,5.382,-4.531,8.585,B-.017,C_BEAM+.013,6748)
    ledgestone(s,-4.57,5.473,-4.273,6.379,B-.012,C_BEAM+.01,6327)
    timber(s,"veneer",-5.212,5.687,B+.005,-5.143,8.548,C_BEAM-.007,-2)
    # Private side of the bedroom opens to the narrow cross hall.
    door(s,-4.847,4.475,B,.938,1.999,pi/2,1.465)
    rect(s,"cream",-4.941,4.422,B+1.974,-4.646,5.535,C_BEAM)
    steel_window(s,(-4.313,8.664,-4.638,8.664),B+.862,C_BEAM-.017,1,(),(),True)
    steel_window(s,(-.948,8.664,-4.319,8.664),B+.862,C_BEAM-.017,4,(.593,),(),True)
    slab(s,"tray",-4.637,8.563,-.864,8.751,B-.24,B+.838,.009)
    rect(s,"cream",-1.09,7.451,B-.004,-.941,8.7,C_BEAM+.009,.005)
    rect(s,"cream",-2.714,6.502,B-.017,-2.566,7.547,C_BEAM+.012,.005)
    for x,u,h in ((-4.415,-4.16,.001),(-4.159,-3.374,1.984),(-3.376,-1.319,.001)):
        rect(s,"cream",x,6.312,B+h,u,6.507,C_BEAM+.006,.007)
    door(s,-4.16,6.405,B,.785,2.011,0,.447)
    # Slatted low cabinet under the shelf in the passage.
    timber(s,"walnut",-3.308,5.711,B+.046,-1.345,6.356,B+.824)
    timber(s,"heartwood",-3.361,5.684,B+.805,-1.308,6.327,B+.852,1)
    for i in range(32):
        x=-3.289+i*.06
        timber(s,"blackwalnut",x,5.681,B+.097,x+.04,5.721,B+.817)
    pottery(s,(-2.861,5.933,B+.85),"amber",1.153,1)
    bowl=(-2.394,5.887,B+.85)
    pottery(s,bowl,"lapis",1.178,3)
    finish(s,"back-corridor",root,display_layer="second")
    s=skin()
    wc(s,-3.975,8.575,.017,0)
    sink(s,-2.712,7.079,.009,-pi/2)
    apron_bath(s,-1.109,7.673,.006,.864,1.609,pi/2)
    finish(s,"back-bath",root,(0,0,B),display_layer="second")

# Assembly: tower_study
def tower_study(root):
    furnishings()
    s=skin()
    # The top storey contains the son's study with a sleeping alcove.
    # Bench and writing surface meet the glazed tower on its east jamb.
    door(s,-4.796,4.499,.008,.706,1.992,pi/2,1.454)
    rect(s,"tray",-5.131,4.443,1.962,-4.59,5.226,2.116)
    wallpack(s,[(-6.214,3.003,-5.37,4.061),(-5.719,3.997,-5.032,4.273)],0,2.081,3371)
    rect(s,"cream",-5.441,4.242,.006,-5.039,4.485,2.08,.004)
    rect(s,"tray",-8.86,4.334,.016,-8.311,4.404,2.088,.004)
    timber(s,"veneer",-8.437,4.343,.679,-7.253,5.397,.725,-1)
    for y in (4.5,5.253):
        timber(s,"stile",-8.417,y,.017,-7.297,y+.043,.691)
    barrel_chair(s,-7.015,4.854,.008,-1.509)
    desk_lamp(s,-7.864,5.135,.725,0)
    for j in range(3):
        box(s,"vellum" if j%2 else "heartwood",(-7.656,4.762,.738+j*.024),
            (.293,.202,.023),-.106+.014*j,.002)
    pottery(s,(-8.181,4.743,.728),"glaze",.806,6)
    wood_wardrobe(s,-7.994,7.971,.009,1.955,.58,2.054,4)
    wood_wardrobe(s,-7.913,6.025,.008,2.039,.557,2.046,4,pi/2)
    finish(s,"tower-study",root,(0,0,C),display_layer="third")
    s=skin()
    cosy_bed(s,(-5.643,6.926,.011),.961,2.048,pi,"umber")
    side_table(s,-6.57,6.174,.011,.558,.499)
    desk_lamp(s,-6.548,6.175,.457)
    k=len(s["v"])
    for j in range(3):
        timber(s,"veneer",0,0,1.083+j*.349,1.982,.213,1.11+j*.349,1)
    for j in range(2):
        library(s,1158+j,0,.009,1.114+j*.349,1.974,.282)
    move_skin(s,(-5.293,8.035,.012),-pi/2,0,k)
    finish(s,"alcove-bed",root,(0,0,C),display_layer="third")

# Assembly: lantern_gallery
def lantern_gallery(root):
    furnishings()
    s=skin()
    # Short plaster returns under the translucent lantern. The stone
    # parapet and red handrail enclose opposite sides of the stairwell.
    rect(s,"sunny",1.093,7.461,-.021,1.182,7.816,2.111,.007)
    rect(s,"tray",1.171,7.664,-.029,1.879,7.894,.814,.012)
    rect(s,"sunny",1.062,6.074,.007,1.18,7.543,2.097,.004)
    rect(s,"cream",1.154,7.504,-.32,1.741,7.647,-.103,.005)
    rect(s,"tray",2.981,6.927,-.031,3.224,7.892,2.101,.008)
    # Under the thin arm of roof visible from the east.
    rect(s,"cream",2.963,7.031,-.047,3.174,7.81,2.119,.009)
    rect(s,"tray",-2.89,6.163,.02,-2.705,7.979,2.077,.006)
    rect(s,"cream",-3.593,6.032,-.005,-2.687,6.195,2.087,.009)
    rect(s,"cream",-1.904,6.797,.003,-1.742,7.518,2.101,.008)
    rect(s,"cream",-2.759,6.777,.004,-1.85,6.894,2.087,.007)
    door(s,-4.426,6.143,.004,.862,1.977,0,.271)
    rect(s,"sunny",-4.611,6.079,1.946,-3.348,6.237,2.087,.007)
    rect(s,"sunny",-4.607,6.043,.005,-4.437,6.237,2.087,.009)
    rect(s,"cream",-4.687,8.749,.011,-.074,8.933,.921,.013)
    steel_window(s,(-.096,8.858,-4.606,8.858),.945,2.061,6,(.356,.714),(),True)
    rect(s,"tray",-.139,7.589,.002,.035,8.951,2.08,.012)
    rect(s,"veneer",-4.568,6.014,.024,-3.569,6.045,.123)
    # Continuous ceiling near the head of the stack. The lantern glass
    # visible above its east half remains inset in the curb.
    rect(s,"cream",-4.29,5.696,2.065,1.167,6.527,2.107)
    rect(s,"cream",-4.363,5.903,2.061,-.064,6.191,2.091)
    # Ceramics and a small footstool at the gallery window.
    footstool(s,(2.132,5.536,.004),.761,.709,"umber",0,True)
    profile=curve([(-.449,.012),(-.422,.24),(-.398,.452),
            (-.346,.499),(-.172,.507),(.19,.501),(.32,.493),
            (.394,.459),(.415,.137),(.453,.02)],4)
    first=len(s["v"])
    for j in range(22):
        v=j/21
        for u,z in profile:
            rip=.013*sin(34*u+v*4)+.009*cos(39*v-2*u)
            s["v"].append((2.132+u+rip,5.525+.736*(v-.5)+rip*.3,.006+z+rip*.754))
    for i in range(21):
        for j in range(len(profile)-1):
            a=first+i*len(profile)+j
            m=a+len(profile)
            key="ochre-cloth" if j%4<2 and i%4<2 else "umber" if j%4>=2 and i%4>=2 else "wool"
            face(s,key,[a,a+1,m+1,m],True)
    for j in (1,2):
        pottery(s,(-1.364+.518*j,7.393,1.323),
                ("amber" if j==0 else "lapis") if j<2 else "glaze",.881+j*.175,(2,3,1,3)[j])
    for j in range(5):
        u=-4.6+(.45+j*2.13)*.791
        rod(s,"tin",(u,4.641,1.994),(u,4.911,1.994),.009,11)
        rod(s,"tray-iron",(u-.047,4.934,1.998),(u+.038,4.934,1.998),.014,12)
    # Raised print on the wall behind the book case.
    timber(s,"ebony",1.052,6.898,.971,1.09,7.443,1.786)
    rect(s,"vellum",1.051,6.921,.988,1.06,7.421,1.771)
    for k in range(5):
        rod(s,"umber",(1.048,7.004+.076*k,1.093),(1.048,7.064+.049*k,1.489+.045*k),.012,8)
    finish(s,"gallery-interior",root,(0,0,C),display_layer="third")
    s=skin()
    wc(s,-3.219,7.566,.002,-pi/2)
    sink(s,-3.695,8.748,.006,0,False)
    apron_bath(s,-.253,7.825,.001,.858,1.652,pi/2)
    finish(s,"study-bath",root,(0,0,C),display_layer="third")

# Assembly: north_link
def north_link(root):
    s=skin()
    # Concrete bridge over the drive, tucked below the flag-paved lookout.
    # Below is the level crossing from the vestibule to the radial stair.
    bedface(s,[(.817,7.491,2.988,13.941)],B,.302)
    paving(s,.806,7.482,2.977,13.967,B,6401,.549)
    rect(s,"tray",.814,7.489,B-.302,1.031,12.288,C-.087,.019)
    rect(s,"tray",2.939,7.817,B-.304,3.165,10.926,B+.752,.021)
    rect(s,"tray",2.916,7.77,B+.705,3.188,10.957,B+.782,.03)
    # Low window in the east side, with a strip of glass next to the door.
    steel_window(s,(3.063,7.785,3.063,10.946),B+.802,C-.187,4,(.465,.875),(),True)
    rect(s,"red",3.017,7.756,C-.195,3.112,10.989,C-.142,.006)
    # The first bridge panel begins at the north face of the bedroom floor.
    steel_window(s,(3.287,6.428,3.287,7.856),B+.036,C_BEAM-.02,2,(),(0,1))
    rect(s,"red",1.239,7.553,B+.014,1.941,7.609,C_BEAM,.004)
    steel_window(s,(3.173,7.561,1.913,7.561),B+.048,C_BEAM-.021,(1.019,),(),(0,))
    rect(s,"tray",3.126,7.539,B-.014,3.329,7.826,C_BEAM+.036,.009)
    ledgestone(s,.694,11.326,1.376,14.054,A-.695,C+.114,1641)
    # Short narrow pier directly under the open west return.
    ledgestone(s,1.139,13.211,2.239,14.281,B-.649,C+.139,3791)
    finish(s,"north-passage",root,display_layer="second")
    s=skin()
    slab(s,"tray",.771,7.855,3.018,13.945,C-.163,C-.048,.026)
    slab(s,"tray",-1.716,12.751,.862,14.391,C-.172,C-.051,.014)
    paving(s,.792,7.853,3.011,13.943,C,1194,.533)
    paving(s,-1.673,12.807,.795,14.364,C,1197,.573)
    bent_edge(s,[(.832,7.779),(.832,12.826),(-1.713,12.826),
                 (-1.713,14.902)],C-.149,C+.695,.191)
    bent_edge(s,[(2.941,7.774),(2.941,13.677),(2.766,13.677),
                 (2.766,14.081)],C-.143,C+.694,.184)
    ledgestone(s,-1.045,13.631,2.177,14.282,C-.034,C+2.229,2984)
    rect(s,"roof-lap",-1.085,13.587,C+.002,2.212,13.622,C+.066,.005)
    rect(s,"roof-lap",2.162,13.618,C+.002,2.21,14.279,C+.074,.005)
    rect(s,"joint",-1.645,13.747,C-.047,.78,14.312,C+.037)
    rect(s,"earth",-1.63,13.776,C+.038,.77,14.298,C+.051)
    finish(s,"lookout",root,display_layer="third")

# Assembly: turn_steps
def turn_steps(root):
    s=skin()
    cx,cy=KNEE
    # Paving in the south quarter is flat up to the first step. Nine
    # wedges in the northern part and four short straight treads make
    # the change to level C. Pitch is interpolated between the levels.
    a=.038
    wedge_step(s,True,(-pi/2,a,1.047,2.643),B,B-.243,1997)
    for j in range(9):
        z=B+(C-B)*(j+1)/13
        t=a+(pi/2-a)*j/9
        u=a+(pi/2-a)*(j+1)/9
        wedge_step(s,True,(t,u,1.047,2.643),z,B-.186,1879+258*j)
    for j in range(4):
        x=cx-.303*(j+1)
        z=B+(j+10)*(C-B)/13
        rect(s,"mortar",x,cy+1.017,B-.266,x+.303,cy+2.651,z-.078)
        for i in range(3):
            y=cy+1.027+i*.534
            slab(s,"flag"+str((j+3*i)%10),x,y,x+.322,y+.53,z-.081,z,.007)
    # Crescent west of the pier joins the next set of stairs directly.
    paving(s,-1.281,14.945,1.778,16.551,C,4138,.53)
    rect(s,"bed4",-1.302,14.936,B+.529,1.778,16.568,C-.05)
    finish(s,"turning-stairs",root,display_layer="walk")
    s=skin()
    curved_wall(s,True,(-pi/2,.041,2.595,2.993),B-.426,B+.894,3843,.129)
    curved_wall(s,True,(.041,.954,2.606,2.989),B-.397,C-.514,3847,.119)
    curved_wall(s,True,(.954,pi/2,2.606,2.988),B-.397,C+.483,3849,.126)
    curved_wall(s,True,(-pi,pi/2,.595,1.043),B-.261,C-.071,3839)
    drum(s,"pit7",.638,B-.265,C+.112,58,(cx,cy,0),.031)
    ledgestone(s,2.171,16.538,cx,16.935,B+.817,C+.53,6581)
    ledgestone(s,1.941,13.993,cx,14.982,B-.293,C+.662,6329)
    # Final catch on the outward-opening leaf.
    rod(s,"tarnish",(3.012,10.903,B+.07),(3.012,10.903,C-.213),.022,13)
    finish(s,"stone-turn",root,display_layer="walk")

# Assembly: radial_lid
def radial_lid(root):
    furnishings()
    s=skin()
    cx,cy=KNEE
    last=C+.006
    for j,(a,b,level) in enumerate(((-pi/2,.158,last),(.158,1.012,C+.892),
            (1.012,pi/2,C+1.687))):
        curved_shelf(s,True,"tray",(a,b,.359,3.052),level-.098,level,.047)
        if j:
            p=fan(a,.363,(last+level)/2-.049)
            q=fan(a,3.009,(last+level)/2-.049)
            box(s,"tray",tuple((p[i]+q[i])*.5 for i in range(3)),
                (2.696,.104,level-last+.095),a,.024)
            for x,y,z in (p,q):
                drum(s,"wax",.05,last-.092,level,27,(x,y,0),.026)
        if not j:
            curved_shelf(s,True,"wax",(a,b,.289,.421),C-.168,C+.675,.034)
            drum(s,"tray",.401,C-.118,C+.664,51,(cx,cy,0),.025)
        last=level
    # Stone pier at the edge of the lower quarter circle, the porcelain
    # vessel on the broad cap and the return at the head of the spiral.
    ledgestone(s,5.476,13.248,5.891,13.711,B+.838,C-.076,7513)
    slab(s,"tray",2.912,14.957,3.033,16.913,C+1.581,C+2.281,.033)
    pottery(s,fan(-1.434,2.774,B+.892),"amber",2.219,1)
    pottery(s,fan(.251,2.804,C-.516),"glaze",1.872,1)
    slab(s,"tray",-1.247,14.367,cx,16.806,C+2.188,C+2.298,.048,.054)
    slab(s,"tray",-1.266,14.347,2.23,14.529,C+2.179,C+2.439,.057,.073)
    # Thin apron over the short straight flight. The rib alongside the
    # viewing platform has no supports at its streaming edge.
    slab(s,"tray",2.215,14.278,3.013,15.831,C+2.197,C+2.295,.033,.052)
    # Anchor the last fold in the rough north return. Keep the opening
    # for the first two horizontal steps at full rise between the walls.
    ledgestone(s,1.887,13.779,2.192,14.747,C+.211,C+2.205,6823)
    ledgestone(s,2.095,14.062,2.99,14.992,C+.621,C+2.147,7612)
    for t0,t1,z in ((.041,.954,C-.519),(.954,pi/2,C+.48)):
        for a in (t0,t1):
            p=fan(a,2.777,z-.276)
            box(s,"pit6",p,(.356,.041,.542),a,.007)
    # The clipped lip beside the planted stone pier seen at level C.
    slab(s,"tray",2.014,13.874,4.437,14.477,C+.767,C+.857,.043,.061)
    roll(s,2.087,13.872,4.384,13.872,C+.811,.043)
    finish(s,"stair-cap",root,display_layer="shade")

# Assembly: covered_walk
def covered_walk(root):
    # The upper steps occur in short groups with half-landings under the
    # vertical joints. Each block has sawn sides and a cleft sloping face.
    s=skin()
    a0,b0=6.148,7.536
    groups=(5,5,5,5,4)
    p,level=0,C
    kk=0
    for i,n in enumerate(groups):
        t0=WALK_T[i+1]-.034
        wedge_step(s,False,(p,t0,a0,b0),level,level-.471,971+i)
        for j in range(n):
            kk+=1
            level=C+(GUEST-C)*kk/24
            t=t0+.048*j
            wedge_step(s,False,(t,t+.048,a0,b0),level,level-.618,7432+173*kk)
            p=t+.048
    wedge_step(s,False,(p,2.862,a0,b0),GUEST,GUEST-.42,8169)
    paving(s,-3.39,28.201,-.871,29.596,GUEST,5744,.438,1.5)
    rect(s,"bed4",-3.386,28.224,GUEST-.612,-.711,29.638,GUEST-.045)
    finish(s,"folded-walk-steps",root,display_layer="walk")
    s=skin()
    # In plan, the exposed right side is on the inside of the curve when
    # ascending. Recessed bronze lights are set low on the sheltered side.
    for i in range(6):
        a=0 if i==0 else WALK_T[i]+.053
        b=WALK_T[i+1]+.053 if i<5 else 2.836
        h=C+(GUEST-C)*min(i*5,24)/24
        curved_wall(s,False,(a,b,7.465,7.956),h-(1.483 if i<4 else 1.262),h+.938,1741+i)
        curved_wall(s,False,(a,b,5.928,6.229),h-1.219,h+.039,8671+i,.074)
        for j in range(2):
            t=(a+b)/2+(b-a)*(j-.5)*.511
            u,v,z=elbow(t,7.436,h+.296)
            box(s,"cast-blue",(u,v,z),(.143,.027,.136),-t,.005)
            box(s,"led",elbow(t,7.42,z),(.084,.013,.079),-t,.003)
            for k in (0,.021,-.021):
                box(s,"brass",elbow(t,7.407,z+k),(.112,.024,.005),-t,.002)
    ledgestone(s,-1.289,16.49,2.215,16.885,C-1.713,C+.993,6172)
    ledgestone(s,-1.32,14.276,1.587,14.931,C-1.093,C+.179,7481)
    finish(s,"walk-retaining-wall",root,display_layer="walk")
    s=skin()
    # Canopy thickness and the relatively fine tapered lip are kept
    # distinct: five vertical risers carry the curved folded plate uphill.
    last=C+2.298
    for i in range(6):
        a=WALK_T[i]
        b=WALK_T[i+1] if i<5 else 2.813
        top=mix(C+2.298,GUEST_LID,i/5)
        curved_shelf(s,False,"tray",(a,b,WALK_IN,WALK_OUT),top-.123,top,.054)
        if i:
            ra=elbow(a,WALK_IN+.032,(last+top)/2-.061)
            rb=elbow(a,WALK_OUT-.034,(last+top)/2-.061)
            mid=tuple((ra[k]+rb[k])*.5 for k in range(3))
            box(s,"tray",mid,(WALK_OUT-WALK_IN-.05,.116,top+.059-last),
                pi/2-a,.027)
            for x,y,z in (ra,rb):
                drum(s,"wax",.054,last-.108,top-.009,20,(x,y,0),.026)
            for z in (last-.063,top-.06):
                rod(s,"tray",(ra[0],ra[1],z),(rb[0],rb[1],z),.061,15)
        if i<5:
            a1=b-.052
            x,y,z=elbow(a1,7.672,C+(GUEST-C)*min(i*5,24)/24+.915)
            for dz,d in ((0,.161),(top-.163-z,.155)):
                box(s,"tarnish",(x,y,z+dz+.023),(d,d,.048),-a1,.006)
                for u in (-1,1):
                    drum(s,"copper",.012,z+dz+.023,z+dz+.06,11,
                         (x+u*.053*cos(a1),y-u*.053*sin(a1),0),.001)
            box(s,"red",(x,y,(z+top-.093)/2),(.088,.098,top-z-.093),-a1,.008)
        last=top
    finish(s,"stepped-canopy",root,display_layer="shade")

# Assembly: motor_court
def motor_court(root):
    furnishings()
    s=skin()
    # Four car bays terminate against the diagonal sandstone retaining
    # wall. The last bay projects beyond the end of the upper rooms.
    a=(-26.729,35.574)
    b=(-4.446,48.441)
    c=(-1.688,43.709)
    pts=[a,(-19.311,39.858),(-10.629,44.87),b,c]
    for j,(p,q) in enumerate(zip(pts,pts[1:])):
        k=len(s["v"])
        length=hypot(q[1]-p[1],q[0]-p[0])
        az=atan2(q[1]-p[1],q[0]-p[0])
        h=2.241 if j<2 else 2.188
        ledgestone(s,-.019,-.197,length+.017,.204,-.832,h-.117,351+j*163,"senw",1.18)
        n=round(length/.971)
        for u in range(n):
            slab(s,"pit"+str((j+7*u)%11),u*length/n+.003,-.253,(u+1)*length/n,.243,h-.122,h,.009)
        move_skin(s,(p[0],p[1],0),az,0,k)
    ledgestone(s,-1.979,34.465,-1.56,43.934,-.477,2.271,1031)
    # Rainwater channels and a low edge wall opposite the large doorway.
    rect(s,"tray",-26.879,30.062,-.66,-9.208,30.283,1.309,.048)
    for i in range(17):
        x=-9.722-i*1.044
        rect(s,"rack",x-.003,30.273,-.113,x+.003,30.291,1.29,.001)
    for y in (31.349,33.445):
        rect(s,"tray-iron",-9.627,y,-.016,-9.136,y+.129,.003,.003)
        for j in range(16):
            x=-9.598+.029*j
            rect(s,"tin",x,y+.004,.002,x+.013,y+.13,.006,.001)
    finish(s,"court-retaining-wall",root,(0,0,GUEST),display_layer="guest")
    s=skin()
    # Keep the splays in plan: the surveyed western apron goes into
    # the cut and the rear eave is tucked below the end retaining wall.
    outline=[(-9.394,29.743),(-1.926,29.746),(-1.926,43.773),
             (-4.48,48.572),(-9.359,45.543)]
    prism(s,"drive",outline,-.592,-.006)
    rect(s,"drive",-11.314,31.466,-.311,-9.293,44.289,-.011)
    # Individual chips on the approach, running from the overhang to the lane.
    r=[7362]
    for j in range(3675):
        x=sample(r,-26.831,-8.464)
        y=sample(r,30.301,48.128+.57735*(x+4.448))
        z=ground(x,y)-GUEST if x< -11.338 else -.004
        radius=sample(r,.011,.054)
        oval(s,("bed2","grit","bed5","bed8","bed0","drive","bed1")[j%7],
             (x,y,z+.006),(radius,radius*.72,radius*.296),6,3,.081)
    finish(s,"court-gravel",root,(0,0,GUEST),display_layer="guest")

# Assembly: carport
def carport(root):
    s=skin()
    furnishings()
    u=GARAGE_2-GUEST
    for i in range(4):
        y=32.586+i*3.221
        ledgestone(s,-9.273,y,-8.284,y+.542,-.09,u-.152,1833+i*511)
        ledgestone(s,-3.113,y,-1.878,y+.546,-.09,u-.172,2817+i*125)
        if i and i<3:
            # Slatted screens close the rear of the bays, leaving a walk.
            rect(s,"slate",-2.939,y+.554,.047,-2.82,y+3.202,2.145)
            for k in range(14):
                h=.071+k*.1476
                timber(s,"stile",-2.994,y+.567,h,-2.915,y+3.19,h+.144,-2,.002)
            for h in (.563,1.516):
                rect(s,"ebony",-3.041,y+.543,h,-2.926,y+3.222,h+.052)
    ledgestone(s,-9.331,45.259,-8.343,45.968,-.261,u-.205,1593)
    rect(s,"tray",-4.399,33.017,.003,-4.122,35.873,u-.095)
    # One recessed bay doubles as a ticket counter, as in the photograph.
    rect(s,"heartwood",-4.763,33.129,.031,-4.388,35.663,.801,.013)
    timber(s,"veneer",-4.833,33.078,.794,-4.212,35.73,.883,-2)
    rect(s,"soot",-4.425,33.606,1.019,-4.391,34.966,1.978,.007)
    for h in (.905,2.046):
        rod(s,"led",(-4.435,33.277,h),(-4.435,35.54,h),.019,14)
    # Signs left without contemporary wording.
    for x,y in ((-9.468,32.675),(-9.037,41.846)):
        for d in (-.117,.117):
            rect(s,"tray-iron",x-.019,y+d-.011,-.004,x+.019,y+d+.011,1.438)
            rect(s,"tarnish",x-.164,y+d-.021,-.006,x+.162,y+d+.022,.018,.002)
        rect(s,"heartwood",x-.023,y-.231,.771,x+.014,y+.231,1.547,.002)
        rect(s,"cream",x-.03,y-.223,.792,x-.022,y+.223,1.538)
        for j in (0,1,3,5):
            h=.989+.074*j
            rect(s,"walnut" if j==5 else "pit6",x-.032,y-.19,h,x-.03,y+.197,h+.014)
    finish(s,"four-bays",root,(0,0,GUEST),display_layer="guest")
    s=skin()
    # Staff sitting room at the south end, with a slightly projecting sill.
    slab(s,"tray",-9.286,29.811,-3.958,30.066,GUEST-.041,GARAGE_2-.153,.019)
    slab(s,"tray",-9.325,29.821,-9.011,31.244,GUEST-.038,GARAGE_2-.152,.009)
    slab(s,"tray",-9.368,31.213,-9.018,32.645,GUEST-.013,GUEST+.324,.017)
    steel_window(s,(-9.268,32.636,-9.268,31.219),GUEST+.355,GARAGE_2-.146,2,(.406,.802,1.215,1.622),(),True)
    rect(s,"cream",-8.371,32.701,GUEST-.007,-5.056,32.953,GARAGE_2-.143,.015)
    door(s,-5.041,32.842,GUEST,.894,2.079)
    rect(s,"tray",-4.133,32.701,GUEST-.015,-3.287,32.951,GARAGE_2-.146,.015)
    rect(s,"tray",-5.07,32.715,GUEST+2.031,-3.865,32.937,GARAGE_2-.133,.015)
    rect(s,"tray",-1.931,30.068,GUEST,-1.692,32.828,GARAGE_2-.157,.018)
    # Painted downpipe against the projecting shoe at the corner.
    rod(s,"rust",(-9.352,29.936,GUEST),(-9.352,29.936,GARAGE_ROOF-.123),.029,17)
    for z in (.396,1.311,2.367,3.514):
        drum(s,"tarnish",.039,z-.019,z+.018,16,(-9.352,29.936,GUEST),.002)
    finish(s,"staff-room-walls",root,display_layer="guest")
    s=skin()
    # The apron along the west front projects far beyond the window
    # plane but dies into the slope before reaching the north terrace.
    shadeband(s,(-11.267,31.45,-9.238,42.505),GARAGE_2,.17,"sw")
    for area,sides in (((-9.297,29.753,-3.29,42.505),"s"),
                       ((-3.299,29.753,-1.702,30.737),"s"),
                       ((-2.113,30.715,-1.702,34.685),""),
                       ((-3.299,34.661,-1.702,42.505),"")):
        shadeband(s,area,GARAGE_2,.17,sides)
    prism(s,"tray",[(-11.269,42.474),(-1.729,42.474),(-1.729,43.925),
          (-4.459,48.488),(-11.269,44.494)],GARAGE_2-.171,GARAGE_2)
    roll(s,-11.264,44.462,-11.264,42.417,GARAGE_2-.086,.084)
    # Divert water above the exposed part of the rear roof.
    prism(s,"ballast",[(-11.211,42.49),(-1.785,42.491),(-1.782,43.906),
          (-4.516,48.303),(-11.203,44.418)],GARAGE_2-.008,GARAGE_2+.019)
    rect(s,"roof-lap",-11.19,31.519,GARAGE_2-.013,-9.293,42.478,GARAGE_2+.022)
    for i in range(4):
        y=33.131+3.222*i
        slab(s,"rack",-8.993,y-.418,-3.342 if not i else -2.49,y-.064,GARAGE_2-.263,GARAGE_2-.165,.008)
        for x in (-8.412,-5.266):
            drum(s,"tray-iron",.096,GARAGE_2-.226,GARAGE_2-.17,28,(x,y+.978,0),.006)
            drum(s,"led",.074,GARAGE_2-.232,GARAGE_2-.224,20,(x,y+.978,0))
    finish(s,"garage-apron",root,display_layer="quarters")

# Assembly: service_quarters
def service_quarters(root):
    s=skin()
    furnishings()
    z=GARAGE_2
    h=GARAGE_ROOF-.157
    wallpack(s,[(-2.253,29.817,-1.688,33.041),(-2.191,34.918,-1.675,38.579),
                (-2.196,40.673,-1.647,42.431)],z-.021,h,2534)
    rect(s,"tray",-9.274,29.815,z,-4.177,30.016,h,.011)
    rect(s,"tray",-9.271,42.158,z,-1.781,42.427,h,.007)
    rect(s,"tray",-9.278,29.791,z,-9.079,31.248,h,.009)
    rect(s,"tray",-9.278,35.302,z,-9.079,38.813,h,.011)
    slab(s,"tray",-9.276,38.792,-9.102,42.422,z,z+.722,.011)
    steel_window(s,(-9.278,35.311,-9.278,31.242),z+.044,h-.102,
        (.575,1.254,2.034,2.801,3.493),(.392,.812,1.208,1.62),(),True)
    steel_window(s,(-9.271,42.396,-9.271,38.809),z+.763,h-.181,5,(.541,),(),True)
    for lo,hi,height in [(31.242,35.317,h-.077),(38.781,42.365,h-.155)]:
        rect(s,"tray",-9.266,lo,height,-9.087,hi,h+.017)
    steel_window(s,(-4.178,29.852,-2.197,29.852),z+.711,h-.092,(.513,1.324),(.607,1.093))
    slab(s,"tray",-4.232,29.795,-2.168,30.007,z-.004,z+.687)
    rect(s,"tray",-4.194,29.813,h-.067,-2.105,30.014,h+.011)
    for a,b in ((33.,34.982),(38.428,40.831)):
        slab(s,"tray",-2.003,a,-1.713,b,z,z+.913,.012)
        steel_window(s,(-1.897,a,-1.897,b),z+.938,h-.034,3,(.641,),(),True)
        rect(s,"tray",-2.045,a,h-.021,-1.711,b,h+.009)
    finish(s,"service-sashes",root,display_layer="quarters")
    s=skin()
    shadeband(s,(-9.601,29.392,-1.732,42.578),GARAGE_ROOF,.164,"senw")
    slab(s,"ballast",-9.546,29.454,-1.791,42.511,GARAGE_ROOF-.007,GARAGE_ROOF+.021,.006)
    for y in (31.246,34.495,37.744,40.993):
        rect(s,"roof-lap",-9.559,y-.019,GARAGE_ROOF+.017,-1.811,y+.02,GARAGE_ROOF+.024)
    finish(s,"quarters-roof",root,display_layer="service-lid")

# Assembly: staff_stair
def staff_stair(root):
    furnishings()
    s=skin()
    # The double stair in the site plan sits between the kitchen end of
    # the guest suite and the service sitting room on the carport level.
    # The exposed steps on the approach and the upper passage are distinct.
    k=len(s["v"])
    inside_stair(s,0,3.777,0,1.14,GUEST,GARAGE_2,13,6218,False)
    move_skin(s,(-2.129,30.854,0),pi/2,0,k)
    ledgestone(s,-3.429,30.673,-3.218,34.701,GUEST-.091,GARAGE_2+.951,5574)
    slab(s,"flag8",-3.461,30.655,-3.215,34.705,GARAGE_2+.925,GARAGE_2+.994,.008)
    rect(s,"tray",-3.238,30.671,GARAGE_2-.063,-2.214,30.791,GARAGE_2+.923,.012)
    rect(s,"tray",-3.979,29.839,GUEST-.052,-3.822,31.621,GARAGE_2-.115,.007)
    door(s,-3.868,31.587,GUEST,.961,2.031,pi/2,.491)
    rect(s,"cream",-3.951,31.584,GUEST+1.996,-3.82,32.591,GARAGE_2-.133,.004)
    rect(s,"cream",-3.979,32.517,GUEST-.008,-3.808,32.85,GARAGE_2-.107,.007)
    # Recess in the plastered back wall, with stone floor to the vestibule.
    for x,y,p,q in ((-9.136,30.051,-3.98,32.743),(-3.983,29.704,-2.094,32.85),
                    (-3.911,32.852,-1.741,34.754)):
        paving(s,x,y,p,q,GUEST+.017,11568,.515)
    # A service door near the head of the returning flight.
    door(s,-4.214,34.464,GUEST,.89,2.079)
    rect(s,"cream",-4.288,34.424,GUEST-.008,-4.212,34.572,GARAGE_2-.092,.008)
    rect(s,"cream",-4.278,34.422,GUEST+2.045,-3.328,34.564,GARAGE_2-.092,.008)
    finish(s,"service-return-stair",root,display_layer="guest")
    s=skin()
    divan(s,(-6.496,30.544,.019),2.718,pi,4)
    lounge_chair(s,(-7.876,32.017,.019),.62)
    lounge_chair(s,(-5.233,31.729,.019),-.379)
    coffee(s,(-6.569,31.776,.019),.769,.624,.446)
    pottery(s,(-6.43,31.723,.469),"glaze",.745,1)
    finish(s,"staff-sitting",root,(0,0,GUEST),display_layer="guest")

# Assembly: staff_beds
def staff_beds(root):
    # Three upper rooms following the historic description. Fit-out and
    # the position of the wardrobes are an interpretation of the alcoves.
    s=skin()
    furnishings()
    h=GARAGE_ROOF-GARAGE_2-.153
    for j,(y0,y1) in enumerate(((29.99,35.096),(35.137,38.601),(38.71,42.263))):
        if j: rect(s,"cream",-9.124,y0-.098,.009,-4.912,y0+.031,h,.008)
        rect(s,"cream",-5.017,y0,0,-4.861,y1-1.172,h,.007)
        rect(s,"cream",-5.017,y1-.296,0,-4.829,y1,h,.007)
        rect(s,"cream",-5.017,y1-1.221,1.973,-4.828,y1-.257,h,.004)
        door(s,-4.943,y1-1.187,.008,.939,2.016,pi/2,.664)
        wood_wardrobe(s,-8.71,y1-.612,.01,1.51,.581,h-.004,4)
        if j:
            cosy_bed(s,(-6.249,y0+.899,.009),1.081,2.06,-pi/2,
                     "cerulean" if j==1 else "wine-cloth")
            side_table(s,-5.432,y0+1.732,.011,.461,.429)
            desk_lamp(s,-5.439,y0+1.766,.459,pi/2)
        else:
            for k in range(2):
                cosy_bed(s,(-6.311,y0+1.099+1.906*k,.009),1.111,2.039,-pi/2,
                         "ochre-cloth" if k else "charcoal")
            side_table(s,-5.544,y0+2.062,.013,.661,.545)
            desk_lamp(s,-5.512,y0+2.117,.461)
        for u in (-8.976,-8.59):
            timber(s,"walnut",u,y0+.681,.021,u+.031,y0+2.02,.733)
        timber(s,"veneer",-9.013,y0+.661,.718,-8.483,y0+2.073,.76,2)
        pottery(s,(-8.779,y0+1.672,.764),"lapis" if j else "glaze",.914,1)
    finish(s,"quarter-beds",root,(0,0,GARAGE_2),display_layer="quarters")
    s=skin()
    rect(s,"cream",-3.736,36.21,0,-3.617,38.039,h)
    rect(s,"cream",-3.729,36.112,0,-2.149,36.313,h)
    rect(s,"cream",-3.739,39.023,0,-3.617,42.269,h)
    door(s,-3.689,38.033,0,1.002,1.981,pi/2)
    rect(s,"cream",-3.736,38.,1.953,-3.616,39.091,h)
    wc(s,-2.762,36.348,.002,pi)
    sink(s,-2.087,37.897,.003,-pi/2)
    apron_bath(s,-2.114,41.962,.002,.892,1.481,pi)
    finish(s,"quarters-bath",root,(0,0,GARAGE_2),display_layer="quarters")

# Assembly: guest_walk
def guest_walk(root):
    # From the last curved step the visitor passes the chimney on the left;
    # the continuous pavement runs below both the solid & perforated eaves.
    s=skin()
    g=GUEST
    fields=[(-3.391,28.199,-1.204,29.773),(-1.878,27.289,-1.203,28.199),(-2.174,29.728,-1.411,31.087),
            (-1.207,26.746,4.493,28.483),(-1.249,28.481,4.369,33.984),
            (4.365,29.648,9.379,34.012),(9.376,29.649,14.26,33.972),
            (4.369,28.485,4.491,29.649),(4.487,27.293,14.261,29.645),
            (14.258,27.286,17.861,33.657),(17.859,30.298,25.819,33.671)]
    bedface(s,fields,g,.578,"joint")
    pavepack(s,fields,g,4391,.547)
    # Broad low steps to the lawn and a retaining wall beneath them.
    for i in range(2):
        x0=6.38-i*.414
        x1=14.181-i*.207
        y=27.297-(i+1)*.387
        z=g-.144-(i*.142)
        rect(s,"joint",x0+.115,y+.039,z-.298,x1-.026,y+.386,z-.023)
        paving(s,x0,y,x1,y+.386,z,1173+i,.687,.532)
    for i in range(4):
        x=25.808+i*.365
        z=g-.131*(i+1)
        ledgestone(s,x,30.666,x+.35,33.647,g-1.815,z-.038,1448+i,"sen")
        paving(s,x-.009,30.659,x+.357,33.637,z,7002+i,.473,.51)
    # The cut in the hill behind the guest room is held by two walls.
    wallpack(s,[(16.572,33.645,26.038,34.048),(27.484,32.783,29.714,33.219)],
             g-1.651,g+.81,1179)
    k=len(s["v"])
    ledgestone(s,0,-.202,1.761,.212,g-1.067,g+.813,8207)
    move_skin(s,(26.016,33.842,0),-.515,0,k)
    for i in range(9):
        x=16.558+i*1.058
        slab(s,"flag"+str((i*3)%9),x,33.614,x+1.053,34.106,g+.806,g+.904,.009)
    # The low projecting stone wall and ledge from the view across the link.
    ledgestone(s,-1.191,26.321,4.732,26.863,g-1.531,g+.667,9911,"senw")
    ledgestone(s,4.714,26.699,6.367,27.392,g-1.066,g+.087,3965)
    ledgestone(s,-1.218,26.772,-.833,27.288,g-1.353,g+.552,4191)
    for j in range(7):
        x=-1.273+j*.867
        slab(s,"pit"+str((j*5+2)%11),x,26.236,x+.861,26.945,g+.665,g+.77,.012)
    wallpack(s,[(3.442,25.925,7.444,26.227),(7.405,26.089,10.673,26.352)],
             g-.964,g-.109,6419)
    finish(s,"upper-patio",root,display_layer="guest")


# Assembly: hill_suite
def hill_suite(root):
    furnishings()
    s=skin()
    g=GUEST
    z=g+88*INCH
    # Guest living room. Two thick ashlar arms frame an open corner fire.
    wallpack(s,[(-1.72,29.743,-.628,31.188),(-1.722,31.164,-1.174,34.201),
                (-1.231,33.694,1.377,34.176),(.432,33.029,1.414,33.725)],
             g-.531,z+.025,6615)
    wallpack(s,[(-1.229,31.091,-.611,33.658),(-.63,33.029,.443,33.693)],
             g+.948,z+.01,4015)
    ledgestone(s,-1.701,29.716,-.717,34.172,z-.007,g+5.341,7738,"senw",1.107)
    ledgestone(s,-.74,33.114,1.356,34.167,z-.031,g+2.956,3314)
    slab(s,"pit1",-1.781,29.676,-.677,34.214,g+5.322,g+5.392,.007)
    for y in (30.426,31.962,33.497):
        rect(s,"deep",-1.523,y-.508,g+5.39,-.873,y+.471,g+5.399,.002)
        for u in (-1,1):
            rect(s,"pit6",-1.203+u*.321,y-.527,g+5.386,-1.101+u*.321,y+.489,g+5.497,.005)
    # Service counter and the passage from the vestibule to the garden.
    for x,y,u,v in [(4.292,28.478,4.534,30.104),(4.292,31.052,4.497,32.351),
                    (4.441,29.545,5.017,29.734),(5.973,29.541,6.149,32.13),
                    (6.023,29.539,12.079,29.753),(6.073,32.062,7.39,32.188),
                    (8.239,32.061,9.38,32.188),(9.244,29.551,9.408,32.281),
                    (9.244,33.217,9.409,33.903),(14.09,32.483,14.279,33.594)]:
        rect(s,"tray",x,y,g-.012,u,v,z,.008)
    rect(s,"tray",4.285,30.057,g+2.047,4.494,31.116,z)
    for x,y,width,a,angle,solid_panel in [(4.392,31.066,.97,-pi/2,1.312,False),
                         (5.015,29.659,.965,0,1.463,False),
                         (7.378,32.128,.864,0,.079,True),
                         (9.326,32.27,.951,pi/2,-1.369,True)]:
        door(s,x,y,g,width,2.073,a,angle,solid_panel)
        box(s,"cream",(x+cos(a)*width/2,y+sin(a)*width/2,g+2.149),(width+.039,.174,.174),a,.004)
    # The ribbon faces the bank. A shallow curb is interrupted at the two
    # terrace openings, including the pair beside the pool.
    ledgestone(s,13.661,33.329,15.483,34.147,g-.44,z+.284,5904)
    for x,y,u,v,h in [(1.314,33.768,13.727,33.992,.519),
                    (12.016,29.552,14.272,29.736,.947),(14.087,29.706,14.272,31.594,.947)]:
        rect(s,"ochre",x,y,g-.121,u,v,g+h,.017)
        timber(s,"veneer",x-.026,y-.046,g+h-.024,u+.031,v+.044,g+h+.026,1)
    finish(s,"guest-chimney-and-walls",root,display_layer="guest")

# Assembly: guest_windows
def guest_windows(root):
    s=skin()
    g=GUEST
    z=g+88*INCH
    steel_window(s,(-1.095,28.536,4.286,28.536),g+.033,z,(.527,1.481,2.425,2.944,3.899,4.859),
                 (1.926,),(1,2,4,5),False,"creek-glass",True)
    steel_window(s,(-1.109,29.773,-1.109,28.548),g+.053,z,2,(.518,1.072,1.663),(0,),True)
    for x,u,n in ((1.378,4.404,5),(4.404,9.332,7),(9.334,13.673,6)):
        steel_window(s,(u,33.862,x,33.862),g+.567,z,n,(.518,1.144),range(1,n,3),True,"creek-glass",True)
    steel_window(s,(14.207,31.59,14.207,32.502),g+.028,z,1,
                 (1.951,),(0,),False)
    # Glass meets glass at right angles. Continuous horizontals, but
    # no post in front of the view from the small desk.
    steel_window(s,(12.036,29.626,12.761,29.626),g+.991,z,1,(.32,.791),(0,),True)
    steel_window(s,(14.207,30.904,14.207,31.592),g+.991,z,1,(.32,.791),(0,),True)
    levels=[g+.99,g+1.31,g+1.781,z-.008]
    for h in levels:
        rect(s,"red",12.758,29.583,h-.019,14.241,29.656,h+.019,.001)
        rect(s,"red",14.177,29.612,h-.018,14.24,30.904,h+.018,.001)
        rect(s,"edge",12.749,29.592,h-.016,14.218,29.664,h-.011,.001)
        rect(s,"edge",14.171,29.613,h-.016,14.214,30.904,h-.011,.001)
    for a,b in zip(levels,levels[1:]):
        solid(s,"creek-glass",[(x,29.616,h) for x,h in
             [(12.756,a),(14.213,a),(14.213,b),(12.756,b)]])
        solid(s,"creek-glass",[(14.213,y,h) for y,h in
             [(29.616,a),(30.911,a),(30.911,b),(29.616,b)]])
    finish(s,"guest-sashes",root,display_layer="guest")


# Assembly: perforated_eave
def perforated_eave(root):
    s=skin()
    z=GUEST_LID
    # The folded concrete canopy flattens into the one over the entrance.
    # Above the south wall a solid parapet steps past the open trellis.
    x0,x1=6.499,16.611
    for i,(x,y,u,v,edges) in enumerate((
            (-4.463,26.769,6.521,29.522,"s"),
            (-1.692,29.504,6.768,34.328,"n"),
            (6.738,31.423,9.134,34.326,"n"),
            (9.128,29.491,13.717,34.325,"n"),
            (13.695,31.741,16.591,34.007,"en"),
            (13.702,29.534,14.456,31.759,""),
            (6.463,29.255,14.473,29.639,""),
            (6.51,27.331,16.583,27.727,"se"),
            (16.471,27.644,16.592,31.803,"e"))):
        shadeband(s,(x,y,u,v),z+i*.00028,.168,edges)
        if u-x>.137:
            rect(s,"ballast" if i<4 else "undercoat",x+.022,y+.021,z+.001+i*.00028,
                 u-.024,v-.029,z+.017+.0011*i)
    pitch=1.008
    for i in range(10):
        x=x0+i*pitch
        if i==9: x=15.456
        y=31.788 if i>=8 else 29.271
        slab(s,"tray",x-.109,27.673,x+.139,y,z-.166,z+.003,.022)
        for u in (27.726,y-.056):
            for a in (-1,1):
                rect(s,"roofcap",x+a*.113-.018,u-.012,z-.011,x+a*.113+.021,u+.048,z+.012,.005)
    # The last two slots are longer and turn onto the pool terrace.
    slab(s,"tray",14.399,31.573,16.632,31.755,z-.167,z+.006,.015)
    slab(s,"tray",-.012,26.62,6.586,26.891,z-.129,z+.719,.025)
    slab(s,"tray",6.478,26.891,6.675,27.587,z-.143,z+.717,.019)
    slab(s,"tray",6.499,27.23,x1,27.449,z-.146,z+.715,.025)
    slab(s,"tray",x1-.151,27.258,x1+.061,33.248,z-.159,z+.712,.023)
    slab(s,"tray",-.038,26.66,.124,28.551,z-.019,z+.704,.021)
    # Geometric flashing and skylight over the bath.
    for x,y,u,v in [(6.706,29.565,6.843,31.492),(9.043,29.581,9.178,31.488),
                    (6.811,29.541,9.095,29.732),(6.815,31.339,9.057,31.503)]:
        rect(s,"ledge",x,y,z-.169,u,v,z+.191,.007)
        rect(s,"roof-lap",x-.018,y-.013,z+.161,u+.019,v+.009,z+.221,.004)
    for i in range(5):
        x=6.826+i*.451
        rect(s,"rust",x-.016,29.674,z+.187,x+.016,31.416,z+.224,.002)
        if i<4:
            solid(s,"creek-glass",[(x,29.683,z+.204),(x+.459,29.683,z+.204),
                                    (x+.459,31.404,z+.204),(x,31.404,z+.204)])
    # A small fixture under the end beam seen from the spring outlet.
    slab(s,"cast-blue",16.271,27.306,16.448,27.457,z-.238,z-.14,.033)
    rect(s,"led",16.298,27.331,z-.239,16.418,27.438,z-.23,.004)
    finish(s,"guest-pergola",root,display_layer="hut-roof")

# Assembly: upper_hearth
def upper_hearth(root):
    furnishings()
    s=skin()
    g=GUEST
    rect(s,"soot",-1.194,31.047,g+.011,-1.072,33.657,g+.964)
    rect(s,"soot",-1.124,33.517,g+.009,.429,33.738,g+.969)
    rect(s,"tray-iron",-1.19,31.165,g+.894,-.526,33.07,g+.95,.008)
    rect(s,"steel",-.537,32.95,g+.903,.537,33.524,g+.946,.008)
    slab(s,"hearthstone",-1.054,31.163,.582,33.492,g-.015,g+.097,.021)
    fireside(s,-.514,32.791,g+.09,1.235,.721)
    for i in range(3):
        x=.588+.072*i
        rod(s,"brass",(x,32.851,g+.015),(x,32.851,g+.658),.008)
        ring(s,"brass",.021,g+.657,.004,21,6,(x,32.851,0))
        rect(s,"tray-iron",x-.019,32.807,g+.011,x+.019,32.863,g+.151,.003)
    rect(s,"tray-iron",.559,32.764,g,.782,32.918,g+.023,.004)
    timber(s,"veneer",.262,32.943,g+1.133,1.541,33.138,g+1.176,1)
    pottery(s,(.811,33.042,g+1.175),"cerulean",1.073,3)
    timber(s,"heartwood",4.002,31.142,g+.069,4.311,32.213,g+.536)
    timber(s,"veneer",3.976,31.134,g+.519,4.342,32.234,g+.556,1)
    finish(s,"pavilion-fire",root,display_layer="guest")


# Assembly: guest_seats
def guest_seats(root):
    furnishings()
    s=skin()
    g=GUEST
    divan(s,(2.712,33.182,g),2.567,.0,4,(0,3))
    lounge_chair(s,(.697,30.123,g),2.761)
    lounge_chair(s,(3.246,30.431,g),-2.187)
    carpet(s,1.926,31.471,2.721,2.086,g+.003,.024)
    coffee(s,(1.966,31.655,g+.007),1.156,.686,.412)
    pottery(s,(1.789,31.805,g+.422),"glaze",1.472,1)
    butterfly(s,(.126,27.686,g),.523)
    butterfly(s,(3.818,27.623,g),-.839)
    coffee(s,(1.031,27.478,g),.572,.413,.338)
    finish(s,"pavilion-seats",root,display_layer="guest")


# Assembly: guest_night
def guest_night(root):
    furnishings()
    s=skin()
    g=GUEST
    cosy_bed(s,(10.507,30.917,g),1.585,2.028,pi/2,"faded")
    for y in (30.003,31.983):
        side_table(s,9.748,y,g,.496,.39)
        desk_lamp(s,9.673,y,g+.448,-pi/2)
    carpet(s,11.963,31.625,1.887,3.156,g+.007)
    # Ribbon of shallow storage beneath the facing windows.
    wood_wardrobe(s,10.786,33.342,g,2.777,.39,.491,6)
    barrel_chair(s,13.553,32.629,g,-1.091)
    finish(s,"pavilion-beds",root,display_layer="guest")


# Assembly: bamboo_screen
def bamboo_screen(root):
    furnishings()
    s=skin()
    g=GUEST
    start=len(s["v"])
    timber(s,"heartwood",11.799,29.755,g+.107,14.058,29.942,g+.791,1)
    timber(s,"veneer",11.803,29.759,g+.768,14.088,30.245,g+.814,1)
    timber(s,"veneer",11.806,29.714,g+.919,14.162,29.821,g+.974,1)
    timber(s,"walnut",13.951,29.746,g+.919,14.137,30.277,g+.974,1)
    for x in (11.849,12.061,12.615,13.855):
        timber(s,"stile",x,29.954,g+.027,x+.032,30.191,g+.777)
    # Two hinged pierced panels in front of the end casement.
    for a,u in ((0,11.871),(.267,12.463)):
        k=len(s["v"])
        for j in range(6):
            x=j*.114
            timber(s,"heartwood",x,-.014,.001,x+.024,.014,1.382)
        for j in range(5):
            h=j*.342
            timber(s,"walnut",0,-.013,h,.594,.021,h+.018,1)
        for h in (.052,1.342):
            drum(s,"tarnish",.006,h-.028,h+.028,14,(.596,.017,0),.002)
        move_skin(s,(u,29.933,g+.813),a,0,k)
    pottery(s,(12.416,30.104,g+.814),"lapis",1.122,2)
    turn(s,"glaze",[(0,.003),(.088,.003),(.128,.097),(.14,.209),(.133,.212),
         (.13,.191),(.102,.079),(.081,.019),(0,.019)],40,(13.097,30.026,g+.815))
    for j in range(9):
        x=13.109+.022*cos(j*2.192)
        oval(s,"satin",(x,30.036+.024*sin(j*2.192),g+.929),(.024,.021,.018),9,5)
    # Bronze head on a low foot. Silhouette only, after the corner photo.
    key="cast-high"
    turn(s,"ebony",[(0,0),(.094,0),(.092,.024),(.067,.036),(.045,.106),(0,.108)],
         35,(13.864,29.926,g+.815))
    k=len(s["v"])
    oval(s,key,(0,0,.192),(.092,.08,.129),32,23,.018)
    for j in (-1,1):
        oval(s,key,(j*.086,.003,.181),(.017,.017,.056),13,8)
        oval(s,"tarnish",(j*.036,-.063,.191),(.027,.014,.009),14,8)
        oval(s,key,(j*.038,-.064,.213),(.028,.009,.005),12,8)
    oval(s,"tarnish",(0,-.077,.176),(.012,.017,.037))
    oval(s,"tarnish",(0,-.071,.135),(.021,.008,.005))
    for j in range(5):
        for i in range(16):
            t=i*tau/16+j*.117
            r=.087*cos(j*.298)
            oval(s,"cast-edge",(r*cos(t),.79*r*sin(t),.235+.093*sin(j*.36)),(.017,.016,.017),9,6)
    oval(s,key,(0,0,.338),(.039,.041,.048))
    move_skin(s,(13.864,29.926,g+.861),-2.441,0,k)
    # Inlay and chair at the writing shelf.
    for i in range(27):
        x=11.818+i*.042
        for j in range(3):
            y=30.088+.034*j
            box(s,("wool","flame","ebony")[(i+j)%3],(x,y,g+.818),(.042,.035,.004))
    barrel_chair(s,13.039,30.618,g,-2.775)
    # The desk runs along the east arm. Mirror across the bisector
    # of the window and retain outer winding for the reflected meshes.
    s["v"][start:]=[(14.211-(y-29.617),29.617+(.83*(14.211-x)),z)
                    for x,y,z in s["v"][start:]]
    s["f"]=[f[::-1] if min(f)>=start else f for f in s["f"]]
    finish(s,"pavilion-folding-screen",root,display_layer="guest")


# Assembly: guest_bath
def guest_bath(root):
    furnishings()
    s=skin()
    g=GUEST
    apron_bath(s,9.207,29.932,g,1.93,.77,pi/2)
    sink(s,7.448,29.769,g,pi)
    wc(s,6.186,31.521,g,pi/2)
    for i in range(15):
        z=g+.019+.121*i
        for j in range(16):
            y=29.906+j*.123
            rect(s,"linen" if (i+j*5)%13 else "cream",9.211,y,z,9.255,y+.121,z+.119)
    wood_wardrobe(s,4.821,31.535,g,1.103,.451,2.128,3)
    finish(s,"pavilion-shower",root,display_layer="guest")

# Assembly: cold_spring
def cold_spring(root):
    s=skin()
    g=GUEST
    h=SPRING_LIP
    bottom=SPRING_FLOOR
    water=SPRING_WATER
    paint("tufa","78815b",.039,.617)
    paint("pale-jade","76997d",.117,.328)
    paint("mint","728961",.248,.147,.759)
    paint("concrete-seam","b09467",.041,.608)
    paint("meniscus","b2c2a7",.11,.075,.418)
    # Shell, lining, a rounded coping and the damp band above the water.
    def edge(key,rows):
        # Do not run a rolled edge across the four treads. Both ends die
        # inside thick stone walls. The foot of the lining stays continuous.
        loft(s,key,[row[64:]+row[:33]+[(18.343,row[32][1],row[32][2])] for row in rows],False)
    edge("ochre",[spring_line(.214,bottom-.231),spring_line(.213,h-.113)])
    edge("wax",[spring_line(.105+.108*cos(a),h-.107+.107*sin(a)) for a in circle(0,pi,21)])
    edge("sunny",[spring_line(-.003,h-.107),spring_line(0,water-.067)])
    edge("tufa",[spring_line(0,water-.067),spring_line(.007,bottom+.11),
                  spring_line(-.025,bottom+.023),spring_line(-.099,bottom-.01)])
    solid(s,"tufa",spring_line(.038,bottom))
    solid(s,"joint",spring_line(.215,bottom-.228)[::-1])
    # Slabs on a pronounced green floor. A flag at a corner stays within
    # the shell rather than cutting through the rounded outside return.
    paving(s,17.899,26.686,26.865,29.717,bottom+.038,5191,.506,.55,"bed")
    paving(s,18.429,26.219,26.491,26.692,bottom+.039,5193,.486,.55,"bed")
    paving(s,18.405,29.715,26.41,30.095,bottom+.039,5197,.504,.59,"bed")
    # Construction joints, the minute level line and the outlet cover.
    for i in range(5):
        x=19.128+i*1.608
        for y in (26.153,30.1154):
            sign=1 if y>29 else -1
            path=[(x,y+sign*(.105+.108*cos(a)),h-.106+.107*sin(a)) for a in circle(0,pi,20)]
            tube(s,"concrete-seam",path,.0017,5)
    pts=spring_line(-.003,water+.002)
    tube(s,"meniscus",pts[64:]+pts[:33],.0048,7)
    # Terminate the south rail at the planted box.
    slab(s,"ochre",17.598,27.206,17.82,28.562,bottom-.219,h-.108,.026)
    roll(s,17.705,27.207,17.705,28.535,h-.108,.107)
    # Seal the west return below the upper landing.
    rect(s,"tufa",17.852,28.848,bottom-.009,20.054,30.227,g-.031,.001)
    rect(s,"tufa",17.748,29.941,bottom-.019,18.605,30.338,g-.054,.004)
    for x,y in ((20.81,28.67),(25.947,27.783)):
        drum(s,"tarnish",.142,bottom+.042,bottom+.054,38,(x,y,0),.003)
        for j in range(15):
            d=(j-7)*.016
            u=sqrt(.0168-d*d)
            rod(s,"tin",(x-u,y+d,bottom+.056),(x+u,y+d,bottom+.056),.0047,7)
    finish(s,"spring-basin",root,display_layer="guest")
    s=skin()
    rows=[]
    # Use a radial fillet at the four corners of the rippled water sheet.
    for j in range(108):
        v=j/107
        y=SPRING_Y+SPRING_D*v
        def inset(r,d): return r-sqrt(max(0,r*r-max(0,r-d)**2))
        left=SPRING_X+inset(1.061,SPRING_D*v)+inset(.551,SPRING_D*(1-v))
        if y>27.983: left=max(left,20.026)
        right=SPRING_X+SPRING_W-inset(.987,SPRING_D*v)-inset(.798,SPRING_D*(1-v))
        row=[]
        for i in range(224):
            x=mix(left-.005,right+.005,i/223)
            d=hypot(x-20.289,y-28.232)
            dz=.00121*sin(x*13.13+y*6.341+.495*sin(x*3.7-y*3))
            dz+=.00176*sin(x*3.391-y*7.72)*cos(x*5.02+1.3*y)
            dz+=.0023*sin(d*37)/(1+d**1.8)
            dz+=.00063*cos(23.9*x+9.658*y)
            row.append((x,y,water+dz))
        if y>27.983 and rows[-1][0][0]<19:
            rows.append([(x,y-.001,z) for x,v0,z in rows[-1]])
        rows.append(row)
    loft(s,"mint",rows,False)
    finish(s,"mountain-water",root,display_layer="water")

# Assembly: stepping_stones
def stepping_stones(root):
    furnishings()
    s=skin()
    g=GUEST
    h=SPRING_LIP
    # Four steps out of the dry terrace. Stone wrapped around the spring,
    # a single narrow level landing and a separate set of submerged treads.
    ledgestone(s,17.707,27.898,20.102,28.932,SPRING_FLOOR-.074,h+.014,6531,"senw",.872,True)
    ledgestone(s,17.745,30.004,20.108,30.583,SPRING_FLOOR-.074,h+.023,5831,"senw",.917,True)
    ledgestone(s,18.802,28.929,20.108,30.097,h-1.095,h-.132,7891)
    for j in range(4):
        z=mix(g,h, (j+1)*.25)
        x=17.497+j*.309
        rect(s,"joint",x+.024,28.896,g-.063,x+.309,30.046,z-.034)
        slab(s,"flag"+str((2*j+7)%10),x-.009,28.893,x+.338,30.017,z-.081,z,.009)
    for i in range(3):
        x=18.718+i*.477
        for j in range(2):
            y=28.951+j*.548
            slab(s,"bed"+str((3*i+j)%10),x,y,x+.474,y+.541,h-.026,h+.013,.003)
    slab(s,"flag5",18.686,28.887,20.197,30.124,h-.137,h+.004,.011)
    for i in range(3):
        x=17.649+i*.841
        slab(s,"pit"+str((4*i+5)%11),x,30.022,x+.837,30.647,h+.019,h+.126,.011)
    # Set the earth and fronds below the top of the coping.
    for x,y,u,v in [(17.823,27.844,20.174,28.086),(17.866,28.655,20.162,28.997),
                    (17.735,28.033,18.116,28.677),(19.819,28.039,20.177,28.711)]:
        slab(s,"flag"+str(int(12*x)%10),x,y,u,v,h+.017,h+.129,.015)
    rect(s,"earth",18.058,28.069,h-.031,19.871,28.693,h+.075)
    # The fine, flat steps on the pool side are bracketed at the wall.
    for i in range(6):
        x=20.075
        y=29.771-i*.306
        z=h-.091-.136*i
        rect(s,"deep",x-.084,y-.149,z-.103,x+.31,y+.135,z-.054,.009)
        slab(s,"pit"+str((5*i+3)%11),x-.027,y-.181,x+.468,y+.169,z-.055,z,.007)
    # Flagged pad and the ledge supporting the bronze at the round end.
    ledgestone(s,26.687,28.426,27.41,29.392,g-.879,h-.055,2329,"senw",.842)
    slab(s,"flag5",26.552,28.18,27.519,29.425,h-.063,h+.056,.013)
    drum(s,"flag3",.258,h+.055,h+.086,51,(26.901,28.547,0),.004)
    for i in range(3):
        x=26.357+i*.416
        slab(s,"flag"+str((6*i+2)%9),x,29.427,x+.408,30.416,g+.293,h+.047,.012)
        ledgestone(s,x+.024,29.624,x+.383,30.347,g-1.312,g+.313,3162+i,"senw",1.2)
    finish(s,"upper-pool-steps",root,display_layer="guest")
    s=skin()
    # Extents and crossing gestures estimated from the view across the pool.
    # Rounded broad chisel marks change width and taper toward the throat.
    def block(a,b,key,start,w,d):
        k=len(s["v"])
        rows=[]
        for j in range(16):
            t=j/15
            f=1-.134*(2*t-1)**2+.021*sin(j*.975)
            if j in (0,15): f*=.936
            row=[]
            for i in range(28):
                u,v=cos(tau*i/28),sin(tau*i/28)
                x=w*f*abs(u)**.672*(1 if u>0 else -1)
                y=d*f*abs(v)**.853*(1 if v>0 else -1)
                row.append((x*.936+.027*sin(pi*t),y,t*start+.036*x))
            rows.append(row)
        loft(s,key,rows,caps=True)
        move_skin(s,b,a[0],a[1],k)
    for angles,p,length,w,d,key in [
        ((-.15,-.423),(0,.029,.003),.291,.136,.118,"cast-edge"),
        ((-1.556,-1.336),(-.213,-.061,.261),.434,.149,.082,"patinated"),
        ((1.34,.638),(-.204,.017,.168),.356,.128,.098,"cast-edge"),
        ((.51,.792),(.085,-.018,.114),.421,.133,.081,"patinated"),
        ((2.401,-.819),(.212,.043,.291),.284,.118,.082,"patinated"),
        ((-.504,1.216),(.148,.181,.422),.392,.079,.113,"cast-edge"),
        ((-1.544,-.288),(-.113,.057,.331),.218,.099,.068,"patinated")]:
        block(angles,p,key,length,w,d)
    for j in (-1,1):
        clay_form(s,"cast-edge",[(j*.094,-.019,.368,0,0),(j*.093,-.013,.431,.077,.109),
            (j*.094,-.018,.516,.059,.086),(j*.098,.006,.574,.031,.053),
            (j*.108,.015,.596,0,0)],28,j*.807)
    s["v"]=[(x*.827,y*.819,z*.793) for x,y,z in s["v"]]
    finish(s,"spring-bronze",root,(26.901,28.547,h+.088),.778,display_layer="guest")


# Assembly: porch_foliage
def porch_foliage(root):
    furnishings()
    s=skin()
    r=[1303]
    g=GUEST
    for j in range(9):
        x=18.182+.179*j
        spill(s,r,x,sample(r,28.221,28.531),SPRING_LIP+.092,False,"lavender",sample(r,.167,.331),28)
    for x,y,w in [(14.917,27.672,1),(17.188,30.991,.853)]:
        turn(s,"clay",[(0,.005),(.166,.005),(.181,.013),(.189,.041),
             (.194,.056),(.216,.147),(.26,.353),(.292,.399),(.299,.441),
             (.286,.457),(.267,.455),(.262,.414),(.149,.056),(0,.046)],51,(x,y,g))
        for z,d in ((.029,.183),(.093,.207),(.158,.221),(.371,.278),(.445,.289)):
            ring(s,"satin",d,g+z,.008,51,8,(x,y,0))
        drum(s,"earth",.267,g+.345,g+.419,51,(x,y,0))
        for j in range(6):
            spill(s,r,x+sample(r,-.078,.078),y+sample(r,-.089,.089),g+.416,
                  j==2,"petal",sample(r,.246,.473)*w,24)
    finish(s,"porch-fern",root,display_layer="guest")

# Assembly: green_boulder
def green_boulder(root):
    # Below the western bedroom terrace the beds tip visibly toward Bear Run.
    # The rock is its own mesh. Stratum ends, rounded green pads, scree
    # and the little wall recessed into the rock can be edited separately.
    r=[5631]
    s=skin()
    for i in range(12):
        h=(i+.65)*.244
        x=-16.271+.122*h
        y=10.021+.282*h
        count=27
        tint=int(sample(r,0,8))
        rr=1+.088*sin(7.565*i)+.046*sin(28*i)
        a,b=2.158*rr,1.39*rr
        path=[]
        for j in range(count):
            u,v=cos(j*tau/count),sin(j*tau/count)
            dx=(1 if u>0 else -1)*abs(u)**.498*a
            dy=(1 if v>0 else -1)*abs(v)**.434*b
            path.append((dx+sample(r,-.095,.12)+.332*dy,dy+sample(r,-.177,.134),
                         sample(r,-.063,.079)))
        rings=[]
        for d,k in [(0,.879),(.059,.972),(.168,1),(.246,1.026),(.317,.952),(.366,.844)]:
            row=[]
            for u,v,t in path:
                px=x+u*k+sample(r,-.033,.034)
                py=y+v*k+sample(r,-.042,.049)
                pz=9.765+h+d+t+.171*u+.679*v+.074*sin(7*h+u)
                pz=min(pz,13.472+.293*(px+17.266)+.528*(py-11.15))
                row.append((px,py,pz))
            rings.append(row)
        solid(s,"wet-shale",rings[0][::-1])
        for j,(u,v) in enumerate(zip(rings,rings[1:])):
            key="rock"+str((tint+j*3)%10)
            if j==0: key="wet-shale"
            if i>2 and j>2: key="moss"+str((i+j)%9)
            loft(s,key,[u,v],smooth=False)
        solid(s,"moss2",rings[-1])
        if i<3: continue
        for j,(p,q) in enumerate(zip(rings[3],rings[3][1:]+[rings[3][0]])):
            density=.937 if p[1]>10.792 else .428
            if p[0]>-16.047 or sample(r)>.419+density: continue
            for k in range(24):
                t=sample(r)
                px=mix(p[0],q[0],t)+sample(r,-.112,.142)
                py=mix(p[1],q[1],t)+sample(r,-.095,.093)
                pz=mix(p[2],q[2],t)+sample(r,-.024,.111)
                w=sample(r,.016,.136)*density
                if pz<10.514: continue
                oval(s,"moss"+str((i+k*3)%7),(px,py,pz),(w,w*1.296,w*.726),6,3,.16)
    cleave(s,18829,.257,3,.109)
    # Keep the exposed mass away from the paving of the terrace itself.
    s["v"]=[(x,y,min(z,12.864 if x>-17.54 and y<9.756 else 13.319)) for x,y,z in s["v"]]
    finish(s,"tipped-sandstone",root,display_layer="terrain")
    s=skin()
    slab(s,"tray",-16.918,9.483,-16.564,11.034,12.427,13.268,.034)
    slab(s,"tray",-16.911,10.868,-16.108,11.179,12.587,13.267,.022)
    for j in range(34):
        x=sample(r,-18.316,-11.419)
        y=sample(r,10.623,11.965)
        z=ground(x,y)
        if x< -17.173 and y<10.933: continue
        w=sample(r,.093,.533)
        shale(s,r,x,y,z+w*.263,w*1.344,w*.698,w*.877,.128,.101,.196,True,.536,n=10)
    finish(s,"rock-return",root,display_layer="terrain")

# Assembly: passing_trees
def passing_trees(root):
    leaf_colours()
    woody=node("pergola-canopies",root,display_layer="trees")
    # Low branches stay above the perforated trellis. The two mature
    # trees each pass through a notch; one is thinner and further uphill.
    for i,(x,y) in enumerate(TREES):
        body=broadleaf(7683+i*1871,3 if i else 1,.491-i*.079,.161-i*.007,.43)
        plant_copies(body,woody,"rib-maple-"+str(i+1),[(x,y,.73*i,1,1.121-i*.257,A-.039)])
    # The dark vertical bole in front of the tilted outcrop at the west end.
    s=broadleaf(4561,3,.346,.229,.657)
    plant_copies(s,woody,"stone-oak",[(-17.858,9.105,2.408,1.144,.983,10.396)])
    # Mixed crown along the forecourt and the creek's upper reach. Keep
    # the approaches & roof outlines visible from the bridge and the path.
    s=broadleaf(4732,2,.513,.158)
    plant_copies(s,woody,"gold-birch",[(19.543,6.827,.671,.817,.903),
        (17.108,15.168,.142,.888,.867),(-12.284,17.452,4.42,.854,.721),
        (-2.641,22.371,4.699,.766,.873),(22.224,25.077,2.337,.766,.853)])
    s=broadleaf(6267,0,.429,.168)
    plant_copies(s,woody,"shade-maple",[(7.757,24.278,2.539,.824,.768),
        (11.242,15.581,1.696,.81,.872),(-11.614,24.316,.442,.961,.761),
        (24.901,6.923,1.565,.863,.765),(-21.148,14.534,1.664,1.122,.818),
        (-23.617,3.274,5.876,.929,.894),(-16.875,.092,2.651,.648,.613)])
    # A few projecting branches over the stairs and guest pergola.
    s=broadleaf(26711,3,.371,.178)
    plant_copies(s,woody,"hillside-oak",[(12.421,25.677,2.282,.789,.591),
        (-9.696,18.256,4.913,.764,1.016),(-2.611,18.415,5.178,.521,.785),
        (21.693,21.913,4.398,1.238,.943),(26.425,24.913,3.769,.643,.842),
        (-17.076,16.776,4.843,.9,.818),(3.873,19.143,4.383,.438,.617)])


# Assembly: upland
def upland(root):
    leaf_colours()
    # Deep background rows. Change the height and the radial spread
    # independently to avoid identical silhouettes of instances.
    stand=node("hillside-stand",root,display_layer="woods")
    r=[10435]
    runs=[[],[],[],[],[]]
    for j in range(34):
        i=j%3
        if i==0:
            x=-23.532+j/3*4.593
            y=42.354+sample(r,-1.403,1.562)
            if -12.724<x<-.518: x=sample(r,1.,24.126)
        elif i==1:
            x=sample(r,-21.518,-14.158)
            y=sample(r,37.565,44.227)
            if y<48.48+.577*(x+4.456)+.7: x=sample(r,1.415,14.694)
        else:
            x=sample(r,-.1,24.323)
            y=sample(r,35.787,40.813)
        if -10.894<x<-1.121: continue
        runs[(j*7+3)%5].append((x,y,sample(r,0,tau),sample(r,.711,1.099),sample(r,.67,1.125)))
    for j,(x,y) in enumerate([(-21.376,23.729),(-18.877,20.736),(-14.188,28.437),
            (-20.538,27.519),(-22.847,17.832),(-22.615,9.619),(-17.143,3.751),
            (-20.123,-.758),(25.693,13.874),(23.087,17.683),(26.866,35.127),
            (24.713,4.184),(17.268,22.868),(-2.217,19.913),(7.835,16.233),
            (10.265,21.484),(-3.607,24.525),(-16.262,25.538),(1.616,36.769)]):
        runs[(2*j+3)%5].append((x,y,sample(r,0,tau),sample(r,.656,.938),sample(r,.623,1.041)))
    for j,group in enumerate(runs):
        s=broadleaf(4268+j*6779,(0,3,4,1,3)[j],(.449,.379,.607,.476,.329)[j],.198,distant=True)
        plant_copies(s,stand,"upland-tree-"+str(j+1),group)

# Assembly: ravine_conifers
def ravine_conifers(root):
    leaf_colours()
    s=hemlock(74814)
    stand=node("eastern-hemlocks",root,display_layer="woods")
    # Conifers on the banks do not reach into the waterfalls. The small
    # fir at the western edge rises just short of the stair window.
    plant_copies(s,stand,"ravine-hemlock",[
        (-12.358,-3.289,.432,.641,.393,6.589),(-13.432,-4.553,2.212,.459,.252,3.334),
        (-16.475,-3.811,3.457,.612,.518),(-19.441,-4.386,5.771,.555,.518),
        (-23.634,-4.137,5.727,1.062,1.21),(-21.372,.526,1.48,.822,.825),
        (-23.179,12.623,4.392,.731,.869),(-21.521,24.913,2.748,1.037,1.244),
        (-19.792,39.112,.777,.949,1.339),(-12.977,43.684,4.944,.831,1.097),
        (4.742,39.865,.027,.928,1.762),(7.639,36.946,2.342,.868,1.479),
        (-14.337,19.916,1.936,1.262,1.386),(15.659,23.688,4.165,1,1.422),
        (19.121,24.447,.069,.774,.972),(23.598,36.123,4.88,1.131,1.654),
        (29.102,33.279,.573,.654,1.138),(24.115,15.012,3.17,1.141,1),
        (18.293,8.991,1.762,1.036,1.46),(21.271,10.409,.964,.96,1.329)])
    for i,(x,y) in enumerate([(24.187,-15.728),(8.968,-18.214),(.369,-14.081),
                     (1.939,-16.212),(13.941,-16.374),(5.739,-15.546),
                     (2.144,-19.412),(11.959,-20.447)]):
        tag="far-bank-conifer"
        if not i:
            a=finish(hemlock(22716),tag,stand,(x,y,ground(x,y)),i*.787)
        else:
            repeat(a,stand,(x,y,ground(x,y)),i*.787,(.983,.983,.806+.312*sin(.886*i)))


# Assembly: right_bank
def right_bank(root):
    leaf_colours()
    # Upper woods across the stream. Foliage brackets the long view,
    # leaving clear space over the south-west bank used in the photographs.
    r=[3811]
    stand=node("far-bank-shade",root,display_layer="woods")
    positions=[[],[],[]]
    for i in range(18):
        x=sample(r,-2.591,18.511)
        y=sample(r,-19.364,-13.401)
        if abs(x-16.731)<1.776: x-=3.227
        v=sample(r,.566,1.04)
        positions[i%3].append((x,y,sample(r,0,tau),v,sample(r,.617,1.053)))
    positions[0].extend([(-4.111,-17.146,3.091,.702,.692),
                         (26.619,-17.141,6.216,.924,1.077)])
    positions[1].extend([(27.376,-6.863,2.278,.683,.986),(26.815,-15.579,3.07,.676,.989)])
    positions[2].extend([(-6.231,-19.562,4.71,.696,.798),(16.354,-15.263,.632,.831,.848)])
    for i,g in enumerate(positions):
        s=broadleaf(2271+i*607,(3,1,0)[i],.387,.168,distant=True)
        plant_copies(s,stand,"red-maple-"+str(i+1),g)

# Assembly: evergreen_understory
def evergreen_understory(root):
    leaf_colours()
    r=[119444]
    # Great laurel along Bear Run, the guest walk and the exposed ledges.
    # Bias leaf size and density toward the foreground of the visitor route.
    shrubs=node("laurel-thickets",root,display_layer="thicket")
    zones=[[],[],[],[]]
    def bush(x,y,w,h,z=None,palette=-1):
        a=int(sample(r,0,3)) if palette<0 else palette
        floor_z=z if z is not None else ground(x,y)
        if hypot(x+5.602,y-25.209)<1.794: return
        if -7.541<x< -4.512 and y>18.913 and y<25.412:
            h=min(h,max(.542,(18.46-floor_z)*.653))
        if hypot(x-28.078,y-28.8)<1.514: return
        if hypot(x+24.803,y-33.978)<2.043: return
        if x> -7.94 and x< -3.082 and y>21.254 and y<26.498: h*=.733
        # Leave the winding footpath open even where it meets the lower
        # spiral on the west. Hold a continuous margin at shoulder height.
        facing=sample(r,0,tau)
        if x<1.681 and y>12.138 and y<30.031:
            if x< -1.243:
                gap=abs(hypot(x-ELBOW[0],y-ELBOW[1])-6.812)-.793
            else:
                gap=abs(y-15.658)-.818
            if gap<.381: return
            w=min(w,gap*.596)
        # Trim the outer bank clear of both storeys of the staff wing.
        if -9.77<x< -2.544 and 28.818<y<34.061:
            if y>29.269: return
            w=min(w,.472)
        if -1.738<x<1.266 and y>34.521:
            w=min(w,(x+1.764)*.506)
        if hypot(x-4.771,y-23.168)<2.076:
            h=min(h,.734)
            w=min(w,.659)
        floor_z=max(.47*h+.095,floor_z)
        zones[a].append((x,y,facing,w,h,floor_z))
    # The two flanks of the falls: shade on the left, reflected light on
    # the right. Small patches are left free around the sheerest drops.
    for i in range(39):
        x=sample(r,-24.47,-12.285)
        y=northbank(x)+sample(r,1.68,6.102)
        w=sample(r,.704,1.571)
        bush(x,y,w,w*sample(r,.831,1.773))
    for x,y,z,h in [(-14.677,-4.424,2.35,1.421),(-12.331,-1.746,7.523,1.643),
                     (-10.789,-4.015,6.532,.597),(-10.962,-3.412,6.922,1.017),
                     (-10.761,-2.826,7.122,.977),(-9.791,-4.522,6.734,.423),
                     (-11.957,-3.917,6.181,1.319),(-12.927,-2.397,6.741,1.732),
                     (-13.449,-2.523,6.248,2.042),(-11.713,-5.371,2.505,1.011),
                     (-10.296,-4.971,3.192,.357)]:
        bush(x,y,.841*h,h,z)
    for j in range(44):
        x=sample(r,-9.838,15.791)
        y=southbank(x)-sample(r,1.12,4.82)
        w=sample(r,.784,1.736)
        bush(x,y,w,w*sample(r,.85,1.391))
    for j in range(27):
        x=sample(r,-24.688,-11.452)
        y=southbank(x)-sample(r,1.929,6.227)
        w=sample(r,.783,1.434)
        bush(x,y,w,w*sample(r,.579,1.017))
    # Where the drive meets the rock, the trees are underplanted with
    # large dark leaves. Sets on the two sides stay outside the lane.
    for j in range(25):
        x=sample(r,-24.831,-18.499)
        y=sample(r,.536,8.929)
        bush(x,y,sample(r,.931,1.765),sample(r,.923,2.395))
    for j in range(43):
        x=sample(r,-24.217,27.131)
        if -3.174<x<6.643: continue
        y=back_cut(x)+sample(r,1.093,2.721)
        if -10.487<x< -3.073: continue
        bush(x,y,sample(r,.829,1.81),sample(r,.926,2.873))
    for j in range(5):
        x=8.996+j*.958
        y=back_cut(x)+1.274
        bush(x,y,1.375,1.521+.657*sin(3.637*j),z=13.273)
    for j in range(9):
        x=14.838+.284*j
        y=.45+j*.021
        bush(x,y,sample(r,.612,.934),sample(r,1.14,2.261),z=A-.195)
    for j in range(13):
        x=17.802+.175*j
        y=sample(r,-1.761,-.212)
        bush(x,y,.844,1.027,.795*ground(x,y)+1.435)
    # The descending corridor reads as a series of roof lines above an
    # almost continuous mixed hedge, with a few pink blossoms.
    for j in range(31):
        t=.168+2.556*j/30
        for w in (4.831,8.819):
            x=ELBOW[0]-sin(t)*w
            y=ELBOW[1]-cos(t)*w
            if t<.48 and w>7: continue
            width=sample(r,.834,1.161)
            h=sample(r,1.28,2.214)
            z=ground(x,y)-.144
            if w<6:
                z+=.317
                if t>1.971: h=min(h,1.265)
            bush(x,y,width,h,z,3 if j%11==4 and w<6 else -1)
    for i in range(24):
        x=sample(r,-4.74,16.322)
        y=sample(r,17.125,23.97)
        bush(x,y,sample(r,1.124,1.921),sample(r,.871,1.866))
    for i in range(18):
        x=sample(r,16.257,28.345)
        y=sample(r,17.802,24.687)
        bush(x,y,sample(r,.911,1.998),sample(r,1.004,2.197))
    for i in range(27):
        x=sample(r,-.804,25.537)
        y=sample(r,35.532,39.081)
        bush(x,y,sample(r,1.239,1.986),sample(r,1.817,3.311))
    for i in range(8):
        bush(28.916,25.477+i*.835,.963,2.181,ground(28.916,25.477+i*.835)-.087)
    for i in range(15):
        x=sample(r,-23.482,-10.384)
        y=48.593+.577*(x+4.422)+sample(r,.908,2.19)
        bush(x,y,1.732,sample(r,1.77,3.766))
    # Low ground cover across the two exposed banks of the ravine.
    for i in range(38):
        x=sample(r,-25.213,-7.869)
        y=sample(r,-20.771,-16.823)
        h=sample(r,.382,1.372)
        bush(x,y,sample(r,.867,1.882),h)
    for i in range(15):
        x=sample(r,4.996,16.602)
        y=sample(r,15.041,18.971)
        bush(x,y,sample(r,.835,1.758),sample(r,.68,1.532))
    for i in range(16):
        x=sample(r,-22.003,-11.261)
        bush(x,sample(r,14.041,18.162),1.516,1.673)
    for j,group in enumerate(zones):
        tag="mountain-laurel-"+str(j+1)
        plant_copies(laurel(1483+5763*j,5 if j!=1 else 3,j==3),shrubs,tag,group)

# Assembly: shower
def shower(root):
    # Scattering breaks up white water. Thin partial sheets sit behind
    # the falling strings. The breaks become wider towards the impact.
    s=skin()
    r=[278124]
    speed_curve=((-7.13,1.433),(-7.52,1.84),(-7.882,1.38),(-8.48,1.62),
                 (-9.176,1.707),(-9.646,1.084),(-10.261,1.456))
    profile=tuple(reversed(speed_curve))
    end=sqrt((STREAM-.04-POND)/4.905+.066**2)-.066
    for i in range(122):
        y=sample(r,-10.203,-7.171)
        u=through(y,profile)+sample(r,-.286,.127)
        phase=sample(r,0,tau)
        drift=sample(r,-.265,.462)
        w=sample(r,.013,.062)
        vertex=[]
        for j in range(57):
            t=j/56
            x0,y0,h=flow_point(y,u,end*t,phase,drift)
            x0+=sample(r,-.046,.062)*(.236+t)
            y0+=.017*sin(31.7*t+phase)*t
            vertex.append(len(s["v"]))
            for k in (-1,0,1):
                v=k*w*sample(r,.603,1.824)*(.58+t*.373)
                s["v"].append((x0+v*.751+sample(r,-.023,.013),y0+v,
                            h+sample(r,-.056,.056)*t))
            if j:
                a=vertex[-2]
                b=vertex[-1]
                if sample(r)<(.075+.296*t): continue
                for k in range(2):
                    tint=sample(r)
                    key="wake" if j<5 else "fall-lace" if tint<.39 else "cascade" if tint<.85 else "ice"
                    face(s,key,[a+k,b+k,b+k+1,a+k+1],True)
            if j>8 and sample(r)<.734:
                x=x0+sample(r,-.462,.183)*t
                d=y0+sample(r,-.218,.298)*t
                radius=sample(r,.005,.022)
                oval(s,"fall-lace" if j%4 else "whitecap",(x,d,h),(radius,radius*.731,
                     radius*sample(r,1.24,5.662)),4,3,.137)
    for i in range(126):
        y=sample(r,-10.161,-7.159)
        p,q,z=flow_point(y,through(y,profile)+sample(r,-.363,.324),end,0,sample(r,-.294,.433))
        a=sample(r,0,tau)
        for k in range(11):
            w=sample(r,.034,.18)*(1-k*.053)
            x=p+cos(a)*k*.073
            y=q+sin(a)*k*.091
            h=surface(x,y,True)+sample(r,.006,.147)*(1-k*.064)
            oval(s,("froth","wake","fall-lace","whitecap")[k%4],
                 (x,y,h),(1.9*w,w,w*sample(r,.659,1.863)),6,3,.22)
    finish(s,"shattered-spray",root,display_layer="water")

# Assembly: flowering_vine
def flowering_vine(root):
    leaf_colours()
    s=skin()
    r=[4888]
    z=GUEST_LID+.112
    # Long shoots weave around the nine cutouts and drop through several
    # slots. Leaves tilt away from the woody vine and cast a broken shadow.
    for i in range(9):
        x=6.527+1.009*i
        w=1.568 if i<=6 else 4.067
        for j in range(3):
            p=sample(r,0,tau)
            length=sample(r,.581,1.13)*w
            ys=27.447
            xs=x+sample(r,-.072,.068)
            path=[]
            for a in range(24):
                t=a/23
                y=ys+t*length
                u=xs+.19*t*sin(p+t*9.189)+.084*cos(14*t-p)
                h=z+.073*sin(t*7.039+p)+.15*t
                if j>0:
                    u+=.454*sin(t*1.61)
                    if .182<u-x<.812 and y<27.703+w:
                        h-=.459*sin(t*3.22)
                path.append((u,y,h))
                for m in (-1,1):
                    b=1.539+m*sample(r,.747,2.618)
                    key="woods"+str(15+int(sample(r,0,5)))
                    branch_leaf(s,path[-1],b,sample(r,-.87,.93),sample(r,.026,.064),
                                sample(r,.106,.233),key,sample(r,-.861,.521))
            taper(s,"stalk",path,.012,.0034,6)
    limb=[]
    for i in range(121):
        x=6.632+i*.081
        y=27.482+.072*cos(4.561*x)
        limb.append((x,y,z+.082+.047*sin(5.216*x)))
        if i%3==0: spill(s,r,*limb[-1],False,"petal",.242,9)
    tube(s,"bole2",limb,.021,7)
    finish(s,"vine-tendrils",root,display_layer="hut-roof")
    s=skin()
    # Green cover above the end wall and around the edge of the turn.
    for i in range(30):
        x=-.924+3.016*i/30
        spill(s,r,x,13.971,C+2.22,False,"lavender",sample(r,.146,.274),14)
    for i in range(29):
        x,y,h=fan(sample(r,.057,.938),2.749,C-.518)
        if y<14.92: continue
        spill(s,r,x,y,h,False,"lavender",sample(r,.093,.198),8)
    finish(s,"upper-wall-greenery",root,display_layer="shade")

# Assembly: materials_and_grain
def materials_and_grain(root):
    # All texture fields are generated here at material scale. No
    # photograph of the building appears in the model or its textures.
    keys={"joint":.249,"mortar":.245,"cleft":.416,"hearthstone":.285}
    for i in range(len(WALL)): keys["pit"+str(i)]=.426
    masonry_surface("Mill Run sandstone",keys,"rock",1.781,512,714)
    keys={"tray":.064,"edge":.047,"ochre":.089,"sunny":.047,"undercoat":.068,
          "ledge":.084,"rack":.081,"wax":.064,"overhang":.111,"cream":.049,
          "wet-wall":.128,"bridge-path":.26,"tufa":.32,"slate":.297}
    masonry_surface("Light ochre",keys,"ashlar",1.211,384,3032)
    keys={"amber":.036,"table":.058}
    for key in ("satin","pale-wood","walnut","veneer","ply","sapwood","heartwood",
                "stile","burnt","blackwalnut","ebony","oak","bark","endgrain"):
        keys[key]=.132
    masonry_surface("Carpenter grain",keys,"timber",1.153,512,1783)
    keys={"tin":.023,"cast-blue":.177,"patinated":.215,"cast-high":.234,"cast-edge":.216}
    for i in range(len(FLAG)): keys["flag"+str(i)]=.217
    masonry_surface("Waxed flagstone",keys,"ashlar",1.599,384,1235)
    keys={"wet-boulder":.562,"wet-shale":.519,"waterline":.262,"deep":.247}
    for i in range(len(BED)): keys["bed"+str(i)]=.449
    for i in range(len(CLIFF)): keys["rock"+str(i)]=.579
    masonry_surface("Bear Run ledges",keys,"rock",2.872,512,6118)
    keys={"grit":.331,"drive":.535,"earth":.471,"clay":.262}
    for i in range(10):
        keys["loam"+str(i)]=.672
        keys["moss"+str(i)]=.785
    for k in ("loam","sandstone","slate","coal","root"): keys["cut-"+k]=.226
    masonry_surface("Leaf litter",keys,"rock",1.698,512,8425)
    keys={"bole"+str(i):.581 for i in range(7)}
    masonry_surface("Hickory bark",keys,"timber",1.648,384,1127)
