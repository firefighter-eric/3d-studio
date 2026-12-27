"""NVIDIA Endeavor, phase I. Reconstructed faceted enclosure, in metres.
The structural grid is inferred by counting built 12 x 4 ft glazing cassettes.
Local -Y is the bridge elevation. Its ramp continues off the cropped site.
"""
from mathutils import Matrix

ft=.3048
P=12*ft
V=4*ft
S=6*P
THRESHOLD=2.73
OPENING=6.32
TRI=S*sqrt(3)/2
Y0=-11*TRI/3
Z1=3.2
Z2=8.38
APRON=4.58
# Barycentric roof elevations, by distance in bays from the three long sides.
HEIGHT={(0,2,9):10.88,(0,3,8):10.16,(0,4,7):12.26,(0,5,6):14.6,
        (1,1,9):10.32,(1,2,8):12.7,(1,3,7):12.8,(1,4,6):14.79,
        (1,5,5):14.2,(2,2,7):14.09,(2,3,6):14.74,(2,4,5):14.91,
        (3,3,5):13.87,(3,4,4):14.61}
def colours():
    finishes.update({
        "polymer":("d6d8db",.24,.38),"seam-cap":("c3c8c6",.43,.34),
        "rib":("f7f7f4",.26,.34),"valley":("6b7174",.42,.44),
        "sky-diffuser":("b4cfd7",.38,.22),"atrium-glass":("314959",.57,.19),
        "charcoal":("252b30",.58,.33),"shadow-line":("202124",.21,.57),
        "spider":("808486",.69,.25),"smoked-steel":("48545a",.8,.26),
        "seam":("8a8a83",.08,.68),"soffit-white":("d5d5ce",.14,.44),
        "grass0":("789445",0,.86),"grass1":("365620",0,.86),"grass2":("6b783a",0,.86),
        "grass-slope":("53702d",.01,.85),"low-plant":("43582d",.03,.82),
        "alum":("898e90",.61,.45),"screen":("30363b",.15,.42),
        "terrace":("c5bda9",.03,.77),"black-tile":("293338",.55,.28),
        "interior":("3d4343",.23,.55),"desk-oak":("d9bd96",.05,.57),
        "toe":("a4a491",.01,.67),"mat":("484d4d",.02,.71),
    })
    for i,c in enumerate(["417271","4b7574","395966","537c7a"]):
        paint("ig"+str(i),c,.47,.136,.53,light=.48)
    paint("doors","829aa3",.31,.11,.27,light=.26)
    paint("soffit-white","ddddd9",.21,.53,light=.21)
    paint("reveal-white","ddddd9",.21,.53,light=.46)
    paint("desk-oak","e5ddc8",.09,.48,light=.33)
    paint("t5","ffebc8",.03,.42,light=1.32)
    paint("lens","bacdd7",.39,.15,light=.025)

def roof_point(i,j):
    a=(i,j,11-i-j)
    return Vector(((i+.5*j-5.5)*S,(j-11/3)*TRI,HEIGHT[tuple(sorted(a))]))

def in_ring(i,j):
    return max(i,j,11-i-j)<=9 and min(i,j,11-i-j)>=0

def skylight(parent):
    s=skin()
    def outline(side,z):
        return [(side/sqrt(3)*cos(a+pi/2),side/sqrt(3)*sin(a+pi/2),z) for a in circle(0,tau,3)[:-1]]
    width=9*ft
    for d1,z1,d2,z2,key in [(.34,-.19,.34,.12,"flashing"),(.34,.12,.25,.17,"coping"),
                           (.25,.17,.14,.336,"polymer"),(.14,.336,0,.362,"rib"),
                           (0,.362,0,-.21,"cladding")]:
        loft(s,key,[outline(width+d1,z1),outline(width+d2,z2)],smooth=False)
    solid(s,"lens",outline(width,.276))
    solid(s,"sky-diffuser",outline(width,-.181)[::-1])
    for j in range(3):
        a=j*tau/3
        y=-width/sqrt(12)
        for t in [-.83,0,.83]:
            box(s,"alum",radial(a,-y+.061,.22,t),(.084,.071,.078),a,.009)
    return finish(s,"triangular-skylight",parent,edge=width)

def place_light(src,parent,triangle,index):
    a,b,c=triangle
    mid=(a+b+c)/3
    v=(c-mid).normalized()
    n=(b-a).cross(c-a).normalized()
    u=v.cross(n)
    obj=src if not index else repeat(src,parent)
    obj.location=mid
    obj.rotation_euler=Matrix((u,v,n)).transposed().to_euler()

def roof_tile(s,a,b,c,top,lights):
    # Divide by eight to give 9 ft openings in 72 ft triangular bays.
    # Only these selected small triangles are left open in the metal skin.
    count=len(lights)
    slots=[(1,1),(5,1),(1,5),(3,1),(3,3),(1,3)]
    if count==3: slots=[(3,1),(3,3),(1,3)]
    if count==1: slots=[(2,2)]
    holes=set(slots[:count])
    u,v=(b-a)/8,(c-a)/8
    down=Vector((0,0,-.204))
    for i in range(8):
        for j in range(8-i):
            p=a+i*u+j*v
            t=(p,p+u,p+v)
            if (i,j) in holes:lights[slots.index((i,j))]=t
            else:
                solid(s,top,t)
                solid(s,"soffit-white",[(q+down) for q in t[::-1]])
            if i+j<7:
                t=(p+u,p+v+u,p+v)
                solid(s,top,t)
                solid(s,"soffit-white",[(q+down) for q in t[::-1]])
    # Pressed standing seams follow each face, interrupted at roof lights.
    up=Vector((0,0,.022))
    for k in range(1,48):
        t=k/6
        segments=[(.02,8-t-.02)]
        for x,y in sorted(holes):
            if y<=t<=y+1:
                start,end=segments.pop()
                if x-.024>start:segments.append((start,x-.024))
                segments.append((x+1-(t-y)+.024,end))
        for p,q in segments:
            if q-p<.02: continue
            l=a+t*v+up
            beam(s,"seam-cap",l+p*u,l+q*u,.036,.046)
    mean=(a+b+c)/3
    for p,q in [(a,b),(b,c),(c,a)]:
        edge=tuple(sorted((tuple(p),tuple(q))))
        if edge not in s["edges"]:
            s["edges"].add(edge)
            beam(s,"valley",p+up,q+up,.246,.106)
            beam(s,"rib",p+up*4,q+up*4,.091,.066)
            beam(s,"reveal-white",p+down*2.67,q+down*2.67,.239,.694)
            beam(s,"reveal-white",p+down*4.44,q+down*4.44,.497,.08)
        for j in range(1,4):
            a1=p+(mean-p)*j/4+down*1.46
            b1=q+(mean-q)*j/4+down*1.46
            beam(s,"cladding",a1,b1,.078,.225)
    for p in (a,b,c):
        beam(s,"coping",p+down*2.24,mean+down*2.24,.167,.492)

def roof(root):
    main=node("folded-aluminium-canopy",root)
    wells=node("modular-daylights",main)
    source=skylight(wells)
    s=skin()
    s["edges"]=set()
    index=0
    # Distribution by roof band. Individual positions are photographic estimates.
    counts={(2,8,23):3,(2,11,20):3,(2,14,17):3,(1,13,19):3,
            (5,5,23):3,(4,7,22):3,(5,8,20):3,(4,10,19):3,(5,11,17):3,
            (4,13,16):3,(5,14,14):6,(7,7,19):6,(8,8,17):6,(7,10,16):3}
    for i in range(10):
        for j in range(10):
            for coords in [[(i,j),(i+1,j),(i,j+1)],[(i+1,j),(i+1,j+1),(i,j+1)]]:
                if not all(in_ring(x,y) for x,y in coords): continue
                a,b,c=[roof_point(x,y) for x,y in coords]
                x,y=sum(u for u,v in coords),sum(v for u,v in coords)
                k=tuple(sorted((x,y,33-x-y)))
                if k in [(11,11,11),(10,10,13)]:
                    if k==(11,11,11):
                        atrium(main,[roof_point(3,3),roof_point(5,3),roof_point(3,5)])
                    continue
                amount=counts.get(k,0)
                if k==(7,13,13) and x!=7: amount=1
                lights=[None]*amount
                roof_tile(s,a,b,c,"polymer",lights)
                for tri in lights:
                    place_light(source,wells,tri,index)
                    index+=1
    if index!=245: raise ValueError("Daylight count")
    wells["apertures"]=index
    finish(s,"standing-seams-and-steel-triangles",main)
    s=skin()
    for i in range(10):
        for j in range(10):
            if not in_ring(i,j): continue
            p=roof_point(i,j)
            if 5<=max(i,j,11-i-j)<9 and min(i,j,11-i-j)>0:
                drum(s,"cladding",.306,Z1,p.z-.46,22,(p.x,p.y,0))
                for a in circle(0,tau,6)[:-1]:
                    q=p+Vector((cos(a)*2.86,sin(a)*2.86,-.742))
                    beam(s,"coping",p+Vector((0,0,-2.161)),q,.16,.211)
    finish(s,"branching-columns",main)
    return main

def atrium(root,points):
    # Deep triangular central well with ridge glazing and a screened box.
    s=skin()
    down=Vector((0,0,-3.7))
    ctr=sum(points,Vector((0,0,0)))/3
    inner=[ctr+(q-ctr)*.757 for q in points]
    for i,p in enumerate(points):
        q=points[(i+1)%3]
        t,u=inner[i],inner[(i+1)%3]
        checker(s,"polymer",[p,q,u,t])
        beam(s,"valley",p,t,.121,.08)
        for j in range(1,104):
            a=j/104
            beam(s,"seam-cap",p.lerp(q,a),t.lerp(u,a),.032,.037)
    points=inner
    for i,p in enumerate(points):
        q=points[(i+1)%3]
        solid(s,"black-tile",[p,q,q+down,p+down])
        beam(s,"alum",p,q,.38,.23)
        beam(s,"coping",p+down,q+down,.45,.37)
    for j in range(9):
        a,b,c=points
        for i in range(9-j):
            u,v=(b-a)/9,(c-a)/9
            t=a+down+i*u+j*v
            solid(s,"atrium-glass",[t,t+u,t+v])
            if i+j<8:solid(s,"atrium-glass",[t+u,t+u+v,t+v])
            for x,y in [(t,t+v),(t,t+u),(t+v,t+u)]:
                beam(s,"anodised",x,y,.084,.116)
    for i in range(7):
        y=-5.93+i*.287
        rect(s,"shadow-line",-11.5,y,10.231,10.44,y+.28,13.16)
        rect(s,"anodised",-11.5,y,13.155,10.44,y+.28,13.218)
    for j in range(12):
        x=-10.7+j*1.839
        beam(s,"flashing",(x,-6.01,12.526),(x,-6.01,14.225),.038,.059)
        beam(s,"flashing",(x,-6.01,14.19),(x+1.839,-6.01,14.19),.041,.044)
    for x0,y0 in [(-5.13,.82),(4.72,.82)]:
        box(s,"shadow-line",(x0,y0,12.944),(8.15,3.82,4.0))
        box(s,"anodised",(x0,y0,14.99),(8.161,3.834,.10))
        for i in range(8):
            x,y=x0+(i%4-1.5)*1.97,y0+(-.91 if i<4 else .91)
            drum(s,"gasket",.782,15.03,15.112,42,(x,y,0))
            ring(s,"anodised",.74,15.181,.059,48,8,(x,y,0))
            drum(s,"alum",.145,15.111,15.227,22,(x,y,0))
            for j in range(12):
                a=j*pi/12
                box(s,"flashing",(x,y,15.155),(1.31,.027,.026),a)
    finish(s,"triangular-atrium-and-plant",root)

def levels(short):
    return [10.88,10.32,10.88] if short else [10.88,10.16,12.26,14.6,14.6,12.26,10.16,10.88]

def flange(s,short):
    heights=levels(short)
    n=len(heights)-1
    r=16*TRI/3 if short else -Y0
    def edge(j,d,z):
        x=(j-n/2)*S
        if j==0: x-=d/sqrt(3)
        if j==n: x+=d/sqrt(3)
        return Vector((x,-r-d,heights[j]+z))
    for j in range(n):
        a,b=edge(j,0,0),edge(j+1,0,0)
        c,d=edge(j+1,APRON,-.14),edge(j,APRON,-.14)
        down=Vector((0,0,-.73))
        checker(s,"polymer",[d,c,b,a])
        checker(s,"soffit-white",[d+down,a+down,b+down,c+down])
        checker(s,"alum",[d+down,c+down,c,d])
        for k in range(66):
            q=(k+.5)/66
            u=a.lerp(b,q)
            v=d.lerp(c,q)
            beam(s,"seam-cap",u,v,.043,.042)
            beam(s,"cladding",u+down,v+down,.031,.036)
            if k%10==5:
                p=(u+v)*.5
                drum(s,"t5",.107,p.z-.764,p.z-.718,12,(p.x,p.y,0))
        for z,w,key in ((.008,.091,"rib"),(-.125,.044,"valley"),(-.63,.097,"charcoal"),(-.719,.084,"coping")):
            v=Vector((0,-.028,z))
            beam(s,key,c+v,d+v,.065,w)
        beam(s,"cladding",a+down,b+down,.59,.23)
        beam(s,"valley",a,d,.137,.069)
        drum(s,"anodised",.18,a.z+.012,a.z+.18,18,(a.x,a.y,0))
    for j in range(n*3):
        a=j/3
        k=int(a)
        p=edge(k,1.07,.045).lerp(edge(k+1,1.07,.045),a-k)
        box(s,"coping",p,(.162,.25,.09))

def envelope(parent,short):
    s=skin()
    heights=levels(short)
    m=(len(heights)-1)*6
    r=16*TRI/3 if short else -Y0
    flange(s,short)
    def upper(i):
        j=min(m//6-1,int(i/6))
        return heights[j]+(heights[j+1]-heights[j])*(i/6-j)-.717
    def pt(k,h,offset=0):
        # Tilt the glass outward and introduce the two recessed folds.
        pitch=max(0,min(1,(h-Z1)/(upper(k)-Z1)))
        lateral=(k-m/2)*P
        fold=0 if short else 1.09*max(0,1-abs(abs(k-m/2)-10)/8)
        pull=(1-pitch)*(1.02+fold)
        return Vector((lateral*(1-pull/sqrt(3)/(m*P*.5)),-r+pull+offset,h))
    for i in range(m):
        h1=upper(i)
        h2=upper(i+1)
        lo=OPENING if not short and 16<=i<26 else Z1
        # Glass cassettes with slim silicone joints, deep back members, and
        # every fourth bay braced on the room side of the glazing.
        isdoor=not short and i in (2,9,32,39)
        for j in range(10):
            z=max(lo,Z1+j*V)
            t=min(h1,Z1+(j+1)*V)
            u=min(h2,Z1+(j+1)*V)
            if max(u,t)<z+.002:continue
            key="ig"+str((i//6+j//4)%4)
            if isdoor and j<2:key="doors"
            a,b=pt(i,z),pt(i+1,z)
            c,d=pt(i+1,max(u,z)),pt(i,max(t,z))
            if t>z and u>z:
                checker(s,key,[a,b,c,d])
            elif t>z:
                solid(s,key,[a,b,d])
            else:
                solid(s,key,[a,b,c])
            beam(s,"smoked-steel",a,b,.124,.056)
            beam(s,"charcoal",a+Vector((0,.186,0)),b+Vector((0,.186,0)),.172,.098)
            if (isdoor and j<2) or j%2: continue
            for q in [i+.067,i+.933]:
                mid=pt(q,z+.059,-.013)
                box(s,"spider",mid,(.143,.072,.153))
                box(s,"steel",mid-Vector((0,.048,0)),(.065,.046,.072))
        top=pt(i,h1)
        beam(s,"charcoal",pt(i,lo,.108),pt(i,h1,.108),.123,.174)
        beam(s,"gasket",pt(i,lo,-.012),pt(i,h1,-.012),.031,.021)
        beam(s,"charcoal",top,pt(i+1,h2),.216,.162)
        if isdoor:
            for j in [i+.04,i+.5,i+.96]:
                beam(s,"coping",pt(j,lo,-.08),pt(j,lo+2*V,-.08),.108,.089)
            for j in [i+.41,i+.59]:
                rod(s,"chrome",pt(j,lo+.75,-.129),pt(j,lo+1.64,-.129),.022,9)
            beam(s,"coping",pt(i,lo+2*V,-.08),pt(i+1,lo+2*V,-.08),.109,.123)
        if i%6==0:
            beam(s,"reveal",pt(i,lo,.4),pt(i,h1,.4),.24,.279)
            if i>0 and i<m-1 and (short or not 12<=i<=30):
                beam(s,"charcoal",pt(i,lo+.17,.364),pt(i+2,upper(i+2)-.27,.371),.136,.209)
                beam(s,"charcoal",pt(i,lo+.17,.364),pt(i-2,upper(i-2)-.27,.371),.136,.217)
        a=pt(i,Z1,.347)
        b=pt(i+1,Z1,.347)
        for z,key,h in ((3.032,"smoked-steel",.212),(3.182,"gasket",.084),(8.28,"charcoal",.223)):
            if z<lo-.5: continue
            beam(s,key,pt(i,z,.487),pt(i+1,z,.487),.939,h)
    if not short:
        for d in [-1,1]:
            k=21+d*5
            p=pt(k,OPENING-.21,.294)
            for j in (21+d*3,21+d*8):
                q=pt(j,upper(j)-.23,.309)
                beam(s,"shadow-line",p,q,.231,.166)
                for t in [p,q]:
                    box(s,"charcoal",t,(.38,.27,.344),0,.028)
    return finish(s,"corner-cassettes" if short else "twelve-foot-cassettes",parent)

def lobby(parent):
    s=skin()
    y=Y0
    # Tapered entrance and bright reveal under the middle glazing.
    def pt(x,z,v):
        return (x,y+v,z)
    a,b=20.65,18.23
    w=5.22
    for d in [-1,1]:
        def q(x,z,t):return pt(x*d,z,t)
        for j in range(7):
            z=.136+j*.581
            lo=a-(a-b)*(z/4.3)
            hi=lo-.242
            solid(s,"soffit-white" if j%3 else "cladding",[q(w,z,.192),q(lo,z,.192),q(hi,z+.563,.192),q(w,z+.563,.192)][::d])
            beam(s,"precast",q(w,z-.001,.3),q(lo,z-.001,.3),.117,.04)
        for z in [.14,1.01,2.08,3.12]:
            beam(s,"granite",q(w,z,.23),q(w,z,4.35),.04,.052)
        # Deep angled wall returns replace blank infill at both ends.
        solid(s,"limestone",[q(w,0,.195),q(w,4.29,.195),q(w-.948,4.29,4.52),q(w-.948,0,4.52)][::d])
        beam(s,"flashing",q(a,.149,.12),q(b,4.284,.13),.211,.152)
        beam(s,"spider",q(a,.139,.158),q(b+4.2,3.25,.43),.165,.139)
        for j in range(5):
            x=w+.36+2.1*j
            box(s,"seam",q(x,2.14,.204),(.014,.041,4.20))
    rect(s,"soffit-white",-b,y-.238,4.21,b,y+7,4.537)
    rect(s,"charcoal",-b,y-.43,4.418,b,y-.21,4.629)
    rect(s,"terrace",-a-.48,y-5.21,.018,a+.48,y+8,.168)
    for i in range(-10,11):
        beam(s,"seam",pt(1.9*i,.171,-5),pt(1.9*i,.171,8),.013,.009)
    for j in [-1,1]:
        box(s,"t5",pt(j*4,4.181,2.4),(.079,3.77,.019))
    for i in range(-4,4):
        x=1.07*i
        box(s,"doors",pt(x+.535,2.16,4.51),(1.065,.037,4.08))
        box(s,"chrome",pt(x,2.16,4.451),(.056,.082,4.11))
        if -2<=i<2:
            m=pt(x+.482,1.48,4.37)
            drum(s,"steel",.026,.78,2.1,12,(m[0],m[1],0))
    rect(s,"reveal-white",-5.34,y+7.9,.2,5.34,y+7.95,4.24)
    for x in (-2,0,2):
        box(s,"t5",pt(x,3.74,7.75),(1.44,.057,.084))
    rect(s,"charcoal",-5.53,y+4.43,3.04,5.53,y+4.51,3.139)
    # Cut-metal characters on the reveal.
    forms={"2":"abged","7":"abc","8":"abcdefg"}
    lines={"a":((0,2),(1,2)),"b":((1,2),(1,1)),"c":((1,1),(1,0)),
           "d":((0,0),(1,0)),"e":((0,1),(0,0)),"f":((0,2),(0,1)),"g":((0,1),(1,1))}
    for i,d in enumerate("2788"):
        for k in forms[d]:
            p,q=lines[k]
            beam(s,"charcoal",pt(-10.93+i*.326+p[0]*.202,1.96+p[1]*.224,.114),
                 pt(-10.93+i*.326+q[0]*.202,1.96+q[1]*.224,.114),.043,.039,(0,-1,0))
    for d in [-1,1]:
        beam(s,"smoked-steel",pt(4.21*d,.387,4.414),pt(2.15*d,4.157,4.321),.086,.091)
        for k in range(4):
            box(s,"oak",pt(d*(.504+.968*k),1.204,7.36),(.95,.12,2.2))
    obj=finish(s,"trapezoidal-entry-2788",parent,at=(0,0,THRESHOLD-.168*.81))
    obj.scale.z=.81

def workstation(s,x,y):
    box(s,"desk-oak",(x,y,.762),(2.63,1.498,.086))
    for d in [-1,1]:
        box(s,"flashing",(x+1.11*d,y,.37),(.108,1.151,.71))
        box(s,"screen",(x+.61*d,y+.164,1.136),(.713,.096,.431))
        box(s,"spider",(x+.61*d,y+.123,.961),(.07,.12,.345))
        for k in [-1,1]:
            q=(x+.66*d,y+k*.911)
            box(s,"seal",(*q,.456),(.464,.52,.093))
            box(s,"screen",(q[0],q[1]+k*.211,.697),(.48,.09,.548))
            drum(s,"charcoal",.044,.055,.459,8,(*q,0))
            for j in range(2):
                a=j*pi/2
                box(s,"charcoal",(*q,.057),(.642,.034,.057),a)

def base_frame(parent):
    s=skin()
    shell=[tuple(roof_point(i,j)[:2]) for i,j in [(2,0),(9,0),(9,2),(2,9),(0,9),(0,2)]]
    # Recess the slab behind each lobby, keeping the entry sills clear.
    notch=[]
    for k in range(3):
        a=k*tau/3
        for x,r in ((-.982*S*3.5,-Y0*.982),(-19.9,-Y0*.982),(-19.9,-Y0-1),
                    (-6.1,-Y0-1),(-6.1,-Y0-8.58),(6.1,-Y0-8.58),
                    (6.1,-Y0-1),(19.9,-Y0-1),(19.9,-Y0*.982),(.982*S*3.5,-Y0*.982)):
            notch.append(radial(a,r,0,x)[:2])
    prism(s,"granite",notch,2.655,Z1)
    prism(s,"gasket",[(x*.87,y*.87) for x,y in shell],0,2.781)
    prism(s,"mat",[(x*.947,y*.947) for x,y in shell],8.04,Z2)
    prism(s,"black-tile",[(x*.42,y*.42) for x,y in shell],Z1,8.23)
    prism(s,"interior",[(x*.44,y*.44) for x,y in shell],Z2,10.71)
    for p in range(3):
        a=p*tau/3
        for i in range(25):
            t=(i-12)*6.031
            if abs(t)<23: continue
            box(s,"precast",radial(a,-Y0-3.06,1.442,t),(.58,.65,2.845),a,.055)
            box(s,"reveal",radial(a,-Y0-2.452,2.47,t),(5.971,.323,.444),a)
        for d in range(-3,4):
            box(s,"precast",radial(a+pi/3,16*TRI/3-4.11,1.382,d*6.003),(.53,.55,2.76),a+pi/3)
    for i in range(15):
        w=24.22-i*.41
        poly=[(-w,(-20.5+i*.18)),(w,(-20.5+i*.18)),(w*.873,9.5),(.15,28.11),(-w*.87,9.5)]
        prism(s,"gasket",poly,9.376+i*.12,9.457+i*.12)
    finish(s,"concrete-podium-and-heart",parent)
    s=skin()
    workstation(s,0,0)
    desk=None
    for k in range(3):
        for j in [0,1]:
            a=k*tau/3+j*pi/3
            for row in range(2):
                for col in range(42 if not j else 10):
                    x=(col-(20.5 if not j else 4.5))*P
                    if col%10 in [5,6] or not j and abs(x)<19:continue
                    for level in [Z1,Z2]:
                        r=(-Y0 if not j else 16*TRI/3)-6.86-4.17*row
                        if level==Z2 and j and row==0:continue
                        p=radial(a,r,level,x)
                        if desk: repeat(desk,parent,p,a)
                        else:desk=finish(s,"desks-inside-the-curtain-wall",parent,p,a)

def rail(s,a,b,height=1.12,spacing=1.55):
    a,b=Vector(a),Vector(b)
    top=Vector((0,0,height))
    rod(s,"steel",a+top,b+top,.044,12)
    for i in range(1,6):
        v=top*(i*.149)
        rod(s,"anodised",a+v,b+v,.013,7)
    for f in circle(0,1,ceil((a-b).length/spacing)):
        p=a.lerp(b,f)
        beam(s,"zinc",p,p+top,.056,.049)
        box(s,"flashing",p,(.143,.159,.034))

def bank(parent):
    # The doors at the intermediate bays open onto the gallery. The stairs
    # are by the corners. An earthen berm masks the lower storey on this side.
    s=skin()
    stream=[2788]
    def rng():return sample(stream,0,1)
    top=Y0-5.32
    toe=Y0-14.83
    path=[(Y0+.64,.008),(Y0+.64,2.711),(top,2.711),(toe,.082),(toe,.008)]
    loft(s,"grass-slope",[[(x,y,z) for y,z in path] for x in (-65.72,65.72)],caps=True,smooth=False)
    rect(s,"grass-slope",-65.72,Y0,.015,65.72,Y0+2.22,2.837)
    rect(s,"terrace",-65.72,Y0-.49,2.839,65.72,Y0+2,3.197)
    for d in [-1,1]:
        x=d*42.07
        box(s,"paving",(x,Y0-.071,3.203),(5.08,1.98,.023))
        box(s,"granite",(d*43.18,Y0-2.88,2.85),(45.12,4.77,.265))
        box(s,"low-plant",(d*43.18,Y0-2.98,3.006),(45.12,4.71,.164))
        beam(s,"coping",(d*65.77,top,2.7),(d*65.77,toe,.11),.171,.21)
        beam(s,"coping",(d*20.65,top,3.022),(d*20.65,Y0,3.022),.17,.34)
        # Low hedge, perennials and a channel drain.
        for k in range(4):
            x=d*(20.92+k*.24)
            beam(s,"anodised",(x,top,3.11),(x,Y0-.44,3.11),.087,.071)
        for j in range(56):
            x=d*(21.35+j*.785)
            w=.52+rng()*.285
            crown(s,(x,Y0-.94,3.228),(w*.81,w*.88,w*.57),j%3+1,stream)
    # Independent blades breaking up the bank rather than a repeating texture.
    for j in range(22900):
        x=rng()*131.27-65.635
        v=rng()
        y=top+(toe-top)*v
        z=2.706-2.629*v
        height=(.052+.157*rng())*(1+.36*sin(x*4+y*5))
        for k in range(2):
            a=k*pi/2+j*2.399964
            dx,dy=cos(a)*.044,sin(a)*.044
            solid(s,"grass"+str((j%3+k)%3),[(x-dx,y-dy,z-.017),(x+dx,y+dy,z-.017),
                                          (x+dy*1.13,y-.031-dx,z+height)])
    return finish(s,"terraced-native-grasses",parent)

def corner_garden(parent):
    # Sheltered landscaping under the three truncated ends of the building.
    s=skin()
    r=16*TRI/3
    rect(s,"terrace",-21.44,-r-1.7,.009,21.44,-r+8.11,.135)
    rect(s,"reveal",-21.62,-r+7.48,.124,21.62,-r+8,2.96)
    for i in range(-10,11):
        x=i*2.006
        box(s,"seam",(x,-r+2,.137),(.021,7.38,.009))
        box(s,"t5",(x,-r+2,2.717),(.21,.48,.025))
    for d in [-1,1]:
        box(s,"granite",(d*10.96,-r+.32,.291),(20.54,2.73,.342))
        box(s,"understory",(d*10.96,-r+.32,.48),(20.25,2.52,.041))
    stream=[22155]
    for i in range(77):
        x=-20.78+i*.543
        h=sample(stream,.31,.61)
        crown(s,(x,-r+.37,.94),(.6,.93,h),i%4,stream)
    return finish(s,"corner-terrace",parent)

def walls(parent):
    long=envelope(parent,False)
    short=envelope(parent,True)
    short.rotation_euler.z=pi/3
    planted=bank(parent)
    garden=corner_garden(parent)
    garden.rotation_euler.z=pi/3
    for k in [1,2]:
        repeat(planted,parent,az=k*tau/3)
        repeat(garden,parent,az=k*tau/3+pi/3)
        repeat(long,parent,az=k*tau/3)
        repeat(short,parent,az=k*tau/3+pi/3)
    for i in range(3):
        wing=node("recessed-arrival",parent,az=i*tau/3)
        lobby(wing)
        s=skin()
        # A planted slope conceals the podium, with stairways in the gaps.
        for d in [-1,1]:
            for x1,x2 in [(70.18,74.78)]:
                a,b=sorted((x1*d,x2*d))
                path=[(Y0+1.53,.013),(Y0+1.53,3.174),(Y0-.94,3.174),(Y0-9.35,.115),(Y0-9.35,.018)]
                loft(s,"grass-slope",[[(x,y,z) for y,z in path] for x in (a,b)],caps=True,smooth=False)
                for x in [a,b]:
                    beam(s,"granite",(x,Y0-.94,3.16),(x,Y0-9.34,.148),.129,.135)
                beam(s,"low-plant",(a,Y0-.08,3.237),(b,Y0-.08,3.237),.48,.211)
            for xx in [67.91]:
                x=xx*d
                for j in range(19):
                    z=3.201-j*.1621
                    y=Y0+1.17-j*.553
                    box(s,"granite",(x,y,z*.5),(4.31,.562,z))
                    box(s,"coping",(x,y-.258,z+.002),(4.282,.048,.011))
                for k in [-1,1]:
                    p=x+k*2.08
                    rail(s,(p,Y0+.81,3.15),(p,Y0-8.88,.25))
        finish(s,"slopes-and-side-stairs",wing)
    # Finish the side steps at the same toe line as the adjacent bank.
    s=skin()
    for d in [-1,1]:
        box(s,"granite",(d*70.012,Y0-12.05,.0615),(8.92,5.56,.123))
        rail(s,(d*69.99,Y0-9.06,.161),(d*69.99,Y0-14.69,.134),.872)
        box(s,"gasket",(d*72.462,Y0-11.97,.143),(4.876,4.905,.054))
        box(s,"low-plant",(d*72.462,Y0-11.97,.217),(4.811,4.882,.101))
    stairs=finish(s,"exit-landings",parent)
    for i in (1,2):
        repeat(stairs,parent,az=i*tau/3)
    # Elevated walkway at the photographed long elevation, truncated at the site edge.
    s=skin()
    a,b=Vector((-1.09,Y0-3.49,THRESHOLD-.166)),Vector((19.44,Y0-33.04,THRESHOLD-.333))
    lateral=(b-a).cross(Vector((0,0,1))).normalized()
    beam(s,"precast",a,b,6.33,.278)
    for j in range(12):
        p=lateral*(j-5.5)*.52+Vector((0,0,.166))
        beam(s,["zinc","paving","flashing","terrace"][j%4],a+p,b+p,.509,.061)
    for i in range(34):
        p=a.lerp(b,(i+.5)/34)+Vector((0,0,.196))
        beam(s,"soffit",p-3.1*lateral,p+3.1*lateral,.018,.009)
    for d in [-1,1]:
        p=lateral*d*3.02+Vector((0,0,.216))
        rail(s,a+p,b+p)
    for i in range(2):
        p=a.lerp(b,.46+i*.354)
        box(s,"granite",(p.x,p.y,(p.z-.114)/2),(2.64,.68,p.z-.114),.608)
    finish(s,"diagonal-arrival-bridge",parent)

def build(root):
    colours()
    root["cassetteWidth"]=P
    root["cassetteHeight"]=V
    root["structuralPitchEstimate"]=S
    root["skylightCount"]=245
    roof(root)
    base_frame(node("two-office-levels",root))
    walls(node("sloped-glass-and-apron",root))
