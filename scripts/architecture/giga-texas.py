"""Giga Texas, 2022 production building before the south expansion.
X points down the long axis from north to south. -Y faces the highway.
Roof plan coordinates derived from the 2022 Q2 aerial with the 80 ft
parapet and 3,826 ft overall length as controls. Units are metres.
"""
FT=.3048
L=3826*FT/2
W=1128*FT/2
CUT=216*FT
H=80*FT
Z=H-1.04
SIDE=L-CUT
END=W-CUT
poly=[(-SIDE,-W),(SIDE,-W),(L,-END),(L,END),(SIDE,W),(-SIDE,W),(-L,END),(-L,-END)]

def palette():
    finishes.update({
        "grout":("aaa9a6",.19,.79),"skirt":("a2a4a1",.13,.61),
        "doorwhite":("d8dbdf",.33,.39),"louvres":("5b6064",.47,.41),
        "dark-aluminium":("3f474d",.62,.38),"slate":("47505a",.72,.24),
        "sill":("b0b3b5",.74,.38),"mask":("142530",.27,.46),
        "shade":("343636",.15,.87),"conduit":("a5a29c",.49,.55),
        "guard":("dbab35",.21,.39),"traffic":("d44a2d",.16,.36),
        "dock":("242628",.07,.74),"bellows":("181919",.01,.87),
        "cap":("f2f3f0",.23,.29),"tpo":("eeefeb",.035,.65),
        "sealant":("cacac5",.18,.67),"channel":("949493",.33,.42),
        "carrier":("83858a",.63,.43),"frit":("30404b",.43,.34),
        "laminate":("d8ecef",.36,.18),"slats":("7e868b",.37,.55),
        "bus":("465065",.42,.44),"transit":("d1c09c",.19,.58),
        "red-switch":("bc3328",.26,.47),"threshold":("636361",.08,.87),
    })
    for i,k in enumerate(["bfc1bf","c0c2c1","bbbfbe","b7bdbc","c6c7c5","c3c6c5","bfc0bb"]):
        finishes["sandwich"+str(i)]=(k,.066,.68)
    for i,k in enumerate(["163643","193440","213f4a","193039","20424c","162f3f"]):
        paint("band"+str(i),k,.63,.134,.887,light=.14)
    for i,k in enumerate(["1c273a","1a2437","1d2941","202b3e"]):
        finishes["module"+str(i)]=(k,.329,.235)
    paint("curtain","305665",.6,.14,.69,light=.13)
    paint("open-door","314955",.44,.14,.73,light=.17)
    paint("fixture","f4edd3",.089,.34,light=.88)
    paint("signal","69b37a",.09,.28,light=.51)

def shell(root):
    s=skin()
    prism(s,"grout",[(x*.996,y*.993) for x,y in poly],0,Z-.21)
    prism(s,"tpo",[(x*.9996,y*.9989) for x,y in poly],Z-.31,Z)
    # Chamfer mitres, folded coping and washed inner parapet.
    for i,(x,y) in enumerate(poly):
        x1,y1=poly[(i+1)%8]
        a=Vector((x,y,H))
        b=Vector((x1,y1,H))
        q=Vector((x*.99938,y*.99778,H))
        t=Vector((x1*.99938,y1*.99778,H))
        checker(s,"cap",[a,b,t,q])
        down=Vector((0,0,-1.09))
        checker(s,"cladding",[t+down,q+down,q,t])
        beam(s,"anodised",a-(a-q)*.059-Vector((0,0,.073)),
             b-(b-t)*.059-Vector((0,0,.073)),.039,.139)
        for j in range(1,ceil((b-a).length/5.12)):
            v=j/ceil((b-a).length/5.12)
            beam(s,"flashing",a.lerp(b,v),q.lerp(t,v),.019,.011)
    for i in range(-52,53):
        y=i*3.168
        length=L-max(abs(y)-END,0)-.41
        box(s,"sealant",(0,y,Z+.002),(length*2,.039,.008))
    for i in range(-47,48):
        x=i*12.192
        width=W-max(abs(x)-SIDE,0)-.49
        box(s,"sealant",(x,0,Z+.003),(.041,width*2,.009))
    # Fire breaks and expansion joints. The middle east–west rib separates
    # the battery/paint end from the assembly floor.
    for y in [0,77.33]:
        box(s,"channel",(0,y,Z+.213),(L*2-1.11,.901,.427))
        box(s,"cap",(0,y,Z+.44),(L*2-1.09,.939,.072))
        for i in range(-48,48):
            box(s,"flashing",(i*11.83,y,Z+.477),(.044,.952,.039))
    for x in [-298.3,119.6]:
        box(s,"cap",(x,0,Z+.128),(.96,2*W-1.5,.275))
        for d in [-1,1]:
            box(s,"channel",(x+.441*d,0,Z+.068),(.052,2*W-1.39,.142))
    return finish(s,"eight-sided-factory-and-roof",root)

# Profile runs are read on a 1 m grid, with (600,180) at the roof centre.
# They describe *occupied module fields*, including irregular omissions,
# rather than a printed word applied over a uniformly coloured roof.
def arrays(x,y):
    if y<108 or y>271 or 173.1<y<183 or 225<y<227: return False
    if any(a<=x<=a+2.65 for a in
        [86,131,159,222,360,408,454,541,564,582,610,624,670,716,767,822,874,916,1010,1050,1091,1135]):return False
    if 42<x<271:
        if 74<x<115 and 132<y<152:return False
        if 125<y<147 and 167<x<214:return False
        if y<119:
            return not (152<x<162 or 181<x<189 and y>115)
        if y<173:
            if x<76 and y>119+(x-49)*1.09:return True
            if x>224 and y>119+(245-x)*1.05:return not (y<151 and 233<x<246)
            return y>149 and not 130<x<162 and not 77<x<85 and not 188<x<197 and not 240<x<248
        if 118<x<176 and not 131<x<162:return True
        return (89<x<132 and 245<y<250 or 89<x<132 and 250<y<268 or 135<x<177 and 263<y<268)
    if 315<x<471:
        return (y<119 or 149<y<155 and 353<x<455 or y<173 and (y>143+(x-316)*.292 and x<346 or y>145-(x-462)*.716 and x>461)
                or 198<y<237 and (y>207 or x<315+1.23*(y-198) or x>468-(y-198)*1.4)
                or y>265 or y>253 and x>469-(y-253)*1.31)
    if 518<x<716:
        if y<174:return y<122 or x<539 or y>155 and x>570 or x>706-.026*(y-121)**2
        return (x<539 and y<233 or 209<y<238 and x<679 or y>=233 and x<545+.032*(267-y)**2
                or y>265)
    if 720<x<931:
        if y<174:return x<763 or x>792 and x<822 or y<122 and x<822
        return (x<763 or 793<x<822 and y<232 or 229<y<239 and x>794
                or y>265 or x>923 and y>229 or y>249 and x>923-.061*(y-249)**2)
    if 974<x<1151:
        if y<174:return y<125 or x<985+.014*(y-125)**2 or x>1137-.013*(y-125)**2 or y>157
        return x<981 or x>1138 or (1004<x<1108 and 212<y<229) or ((1005<x<1018 or 1094<x<1107) and y>=217) or y>266 and (x<1017 or x>1096)
    return False

def module_row(count):
    s=skin()
    pitch=1.068
    tilt=.099
    for i in range(count):
        x=i*pitch
        box(s,"carrier",(x,0,.286),(1.055,2.012,.048),0,0,tilt)
        a=Vector((x,-.983,.308-.983*sin(tilt)))
        b=Vector((x,.983,.308+.983*sin(tilt)))
        key="module"+str((i*7+i//9+count)%4)
        beam(s,key,a,b,1.016,.016)
        beam(s,"bus",a+Vector((0,0,.011)),b+Vector((0,0,.011)),.012,.005)
        for d in [-1,1]:
            # Tilt shoe and actual support feet.
            y=d*.786
            z=.262+y*sin(tilt)
            box(s,"carrier",(x,y,z*.5),(.102,.073,z))
            box(s,"seal",(x,y,.027),(.245,.191,.054))
    for d in [-1,1]:
        box(s,"dark-aluminium",((count-1)*pitch*.5,d*.786,.24+d*.786*sin(tilt)),(count*pitch,.093,.059))
    return s

def solar(parent):
    collection=node("five-photovoltaic-blocks",parent)
    rows={}
    total=0
    for index,(l,r) in enumerate([(42,271),(315,471),(518,716),(720,931),(974,1151)]):
        letter=node("photovoltaics-"+"TESLA"[index],collection)
        panels=0
        for j in range(80):
            d=1 if j%2 else -1
            y=109+j*2.051
            start=None
            for i in range(ceil((r-l)/1.068)+1):
                x=l+.548+i*1.068
                if x<r-.48 and arrays(x,y):
                    if start is None:start=i
                elif start is not None:
                    count=i-start
                    # Bank by multiples of eight plus a short remainder.
                    # Rotating the same rack in plan reverses the PV tilt.
                    loc=l+.548+start*1.068-600
                    for group in (count-count%8,count%8):
                        if not group:continue
                        x0=loc if d==1 else loc+(group-1)*1.068
                        position=(x0,180-y,Z)
                        angle=0 if d==1 else pi
                        if group in rows:
                            repeat(rows[group],letter,position,angle)
                        else:
                            rows[group]=finish(module_row(group),"racked-modules",letter,position,angle,panels=group)
                        loc+=group*1.068
                    panels+=count
                    start=None
        letter["panelsInReconstruction"]=panels
        total+=panels
    collection["panelCountEstimate"]=total
    print("Individual PV faces",total)

# All elevations are assembled in the frame of the corresponding wall,
# running anticlockwise around the factory. Negative local Y faces out.
def jointed_wall(s,length,lo,hi,exclusions,seed):
    n=ceil(length/(39.75*FT))
    for i in range(n):
        a=-length*.5+i*length/n+.017
        b=a+length/n-.034
        runs=[(a,b)]
        for x,w in exclusions:
            if x+w*.5<a or x-w*.5>b:continue
            cut=[]
            for j,k in runs:
                if j<x-w*.5-.024:cut.append((j,min(k,x-w*.5)))
                if k>x+w*.5+.024:cut.append((max(j,x+w*.5),k))
            runs=cut
        for j,k in runs:
            if k-j<.02:continue
            key="sandwich"+str((i*13+seed*3+i//3+int(hi*7))%7)
            rect(s,key,j,.001+(i%4)*.003,lo+.019,k,.326,hi-.019,.026)

def strip(s,x1,x2,z1,z2,key,dy=.039):
    rect(s,key,x1,dy,z1,x2,dy+.071,z2)

def glass_line(s,x1,x2,z1,z2,i=0,clear=False):
    width=x2-x1
    n=ceil(width/(9.5*FT))
    rect(s,"mask",x1,.47,z1,x2,.552,z2)
    for j in range(n):
        a=x1+j*width/n
        b=a+width/n
        k="curtain" if clear else "band"+str((j//6+i+int(j*.15))%6)
        solid(s,k,[(a,.064,z1),(b,.064,z1),(b,.064,z2),(a,.064,z2)])
        box(s,"frit",(a+.029,.078,(z1+z2)*.5),(.065,.105,z2-z1))
        box(s,"gasket",(a+.029,.024,(z1+z2)*.5),(.017,.035,z2-z1))
        if j%5==0:
            box(s,"sill",(a+.029,.24,(z1+z2)*.5),(.153,.205,z2-z1))
            if clear:
                p=Vector((a,.234,z1))
                q=Vector((b,.234,z2))
                beam(s,"flashing",p,q,.122,.097)
        if clear:
            for z in (z1+.54,z2-.75):
                box(s,"fixture",((a+b)*.5,.315,z),(b-a-.2,.038,.036))
    for z in (z1-.006,z2-.044):
        strip(s,x1,x2,z,z+.083,"dark-aluminium",.006)
        strip(s,x1,x2,z+.071,z+.142,"sill",-.013)

def portals(i):
    sites=[]
    def add(x,w=1.44,kind="door"):
        sites.append((x,w,kind))
    if i==0:
        for base,count in [(-405,10),(-328,9),(-271,6),(-206,8),(-98,4),(18,3),(291,11),(392,10),(456,6)]:
            for k in range(count):add(base+k*5.47,3.772,"dock")
        for x in [-487,-451,-343,-277,-221,-123,-62,4,246,362,380,503]:
            add(x,4.424,"roller")
        for x in [-493,-433,-414,-349,-234.62,-158,-131,-42,42,225,270,375,492]:
            add(x)
    elif i==4:
        for base,count in [(-497,12),(-384,12),(-238,7),(-129,13),(-23,9),(129,7),(211,14),(409,15)]:
            for k in range(count):add(base+k*5.91,3.772,"dock")
        for x in [-414,-294,-255,-151,-35,58,112,198,321,373,504]:
            add(x,5.31,"roller")
            add(x+6.317)
    elif i==6:
        for x,w in [(-95,2.53),(-87.72,2.53),(-81,2.53),(-29.49,6.05),(-2.74,4.33),
                    (19.22,4.07),(54.72,3.42),(62.22,3.42),(83.44,3.42),(97.46,3.42),(103.05,3.42)]:
            add(x,w,"roller")
        for x in [-75.62,-36.7,29.61,58.59,77.38,90.64]:
            add(x,1.27)
    elif i==2:
        for x in [-94,-83,-62,-55,-42,-31,1,11,37,46,63,69,85,94]:
            add(x,4.43,"roller")
        for x in (-73,-49,7,24,76):add(x)
    else:
        for x in [-32,27.4]:
            add(x,1.977 if i!=7 else 2.22)
        add(-12.57,4.68,"roller")
    return sorted(sites)

def roller(s,x,width,kind):
    dock=kind=="dock"
    door=kind=="door"
    lo=1.16 if dock else .037
    hi=4.913 if dock else 2.534 if door else 5.364 if width>4 else 4.183
    a,b=x-.5*width,x+.5*width
    rect(s,"skirt",a,.023,.024,b,.331,lo)
    rect(s,"sandwich1",a,.014,hi,b,.339,5.731)
    rect(s,"shade",a,.584,lo,b,.64,hi)
    for k in [-1,1]:
        t=x+k*(width/2-.064)
        box(s,"dark-aluminium",(t,.257,(lo+hi)/2),(.14,.526,hi-lo))
        box(s,"sill",(t,.002,(lo+hi)/2),(.16,.043,hi-lo))
        if not door:
            t+=k*.401
            drum(s,"guard",.095,.031,.942,12,(t,-.64,0),.023)
            drum(s,"slate",.136,.022,.074,12,(t,-.64,0))
            drum(s,"traffic",.097,.74,.85,12,(t,-.64,0))
    if door:
        mid=(hi+lo)*.5
        box(s,"doorwhite",(x,.073,mid),(width-.144,.149,hi-lo))
        if width>1.68:
            box(s,"dark-aluminium",(x,-.014,mid),(.078,.061,hi-lo))
        for d in ([-1,1] if width>1.68 else [1]):
            tx=x+d*(width/4 if width>1.68 else 0)
            w=(width*.5 if width>1.68 else width)-.318
            box(s,"open-door",(tx,-.016,1.517),(w,.028,1.44))
            rod(s,"chrome",(tx-.19,-.108,.973),(tx+.19,-.108,.973),.031,11)
            for k in [-1,1]:
                rod(s,"anodised",(tx+k*.163,-.012,.973),(tx+k*.163,-.12,.973),.024,8)
        box(s,"fixture",(x,-.178,hi+.236),(.411,.324,.132),0,.017)
        box(s,"dark-aluminium",(x+width*.5+.167,-.064,1.25),(.149,.149,.318))
        box(s,"signal",(x+width*.5+.167,-.141,1.276),(.081,.02,.08))
        box(s,"threshold",(x,-.217,.022),(width+.711,.975,.044))
        return
    n=ceil((hi-lo)/.282)
    for j in range(n):
        z=lo+(j+.5)*(hi-lo)/n
        key="slats" if dock else "dark-aluminium"
        box(s,key,(x,.409,z),(width-.177,.051,(hi-lo)/n-.0125))
        if j==5:
            for k in (-1,1):
                box(s,"mask",(x+width*.246*k,.357,z),(width*.289,.063,.16))
    box(s,"flashing",(x,.246,hi-.087),(width-.15,.536,.174))
    if dock:
        # Elastic shelters, head lintel, leveler plate, two bumpers and
        # independent wheel stops at the truck-height threshold.
        for d in [-1,1]:
            t=x+d*(width*.5+.101)
            box(s,"dock",(t,-.37,2.977),(.315,.77,4.11),0,.041)
            box(s,"bellows",(t-d*.155,-.792,2.977),(.545,.089,4.21))
            for h in [1.64,1.977,2.314]:
                box(s,"transit",(t,-.841,h),(.14,.027,.174))
            box(s,"bellows",(t-.36*d,-.203,.639),(.42,.4,.988))
            box(s,"traffic",(t+.36*d,-.162,1.94),(.094,.17,.32))
            box(s,"guard",(t-d*.619,-2.625,.087),(.243,2.521,.174),0,.069)
        box(s,"dock",(x,-.342,5.103),(width+.48,.774,.42))
        box(s,"bellows",(x,-.798,4.536),(width+.77,.121,.821))
        box(s,"slate",(x,-.098,lo-.076),(width*.69,.577,.152))
        box(s,"fixture",(x,-.084,5.53),(.95,.18,.103))

def west_glass(s):
    # Tapered high band at the entrance in the view from the west.
    lo=-5.2
    hi=260.4
    keys=[(lo,14.811),(77.65,19.05),(183.1,19.05),(hi,14.811)]
    for (x,z),(x1,z1) in zip(keys,keys[1:]):
        n=ceil((x1-x)/2.896)
        for j in range(n):
            a=x+(x1-x)*j/n
            b=x+(x1-x)*(j+1)/n
            p=z+(z1-z)*j/n
            q=z+(z1-z)*(j+1)/n
            tint="band"+str((j//6)%6)
            solid(s,tint,[(a,-.029,14.344),(b,-.029,14.344),(b,-.029,q),(a,-.029,p)])
            beam(s,"gasket",(a,-.052,14.344),(a,-.052,p),.049,.064)
            beam(s,"anodised",(a,-.063,p),(b,-.063,q),.068,.092)
    for d in [-1,1]:
        a=131+d*51.22
        b=131+d*106.6
        solid(s,"vision",[(a,-.078,2.61),(b,-.078,5.834),(a,-.078,5.834)][::d])
        for j in range(16):
            t=j/16
            beam(s,"gasket",(a+(b-a)*t,-.084,2.61+3.224*t),(a+(b-a)*t,-.084,5.834),.054,.067)
        beam(s,"sill",(a,-.087,2.61),(b,-.087,5.834),.127,.096)
    # Recessed curtain wall continues through the pale bands.
    for xl,xr in [(79.7,117.64),(144.36,182.27)]:
        glass_line(s,xl,xr,.09,5.78,3,True)
    for x in [49.31,211.8]:
        box(s,"frit",(x,-.116,5.77),(.063,.073,.149))

def end_wedge(s,x1,x2,z1,z2,reverse):
    h=z2-z1
    n=ceil(abs(x2-x1)/2.881)
    for k in range(n):
        a=x1+(x2-x1)*k/n
        b=x1+(x2-x1)*(k+1)/n
        def f(t):return (z1,z2-h*t) if reverse else (z1+h*t,z2)
        p,q=f(k/n)
        r,t=f((k+1)/n)
        run=[(a,-.021,p),(b,-.021,r),(b,-.021,t),(a,-.021,q)]
        solid(s,"vision",run if b>a else run[::-1])
        beam(s,"gasket",(a,-.044,p),(a,-.044,q),.052,.061)

def walls(root):
    parent=node("precast-envelope",root)
    for i,(x,y) in enumerate(poly):
        u,v=poly[(i+1)%8]
        angle=atan2(v-y,u-x)
        length=hypot(v-y,u-x)
        p=node(["west","sw","south","se","east","ne","north","nw"][i],parent,
               ((x+u)*.5,(y+v)*.5,0),angle)
        s=skin()
        bays=portals(i)
        cutouts=[(a,w) for a,w,k in bays]
        if i==0:cutouts.append((131,102.61))
        jointed_wall(s,length,0,5.752,cutouts,i)
        for x0,w,kind in bays:roller(s,x0,w,kind)
        for j in range(ceil(length/12.192)):
            x0=length*((j+.5)/ceil(length/12.192)-.5)
            box(s,"frit",(x0,-.092,4.786),(.226,.22,.153))
            box(s,"fixture",(x0,-.249,4.792),(.191,.128,.106))
        r=length/2
        if i in [0,1,7]:
            glass_line(s,-r,r,5.752,8.783,i)
            glass_line(s,-r,r,10.997,14.558,i+1)
            cut=[(131,102.61)] if i==0 else []
            jointed_wall(s,length,8.783,10.997,cut,i+3)
            if i==0:
                glass_line(s,79.7,182.3,8.783,10.997,3,True)
                west_glass(s)
        else:
            for j,(z,t) in enumerate([(5.752,8.78),(8.78,11.05),(11.05,14.558)]):
                jointed_wall(s,length,z,t,[],i+j*3)
            for d in [-1,1]:
                if i in [2,6]:
                    end_wedge(s,d*r,d*(r-28.6),10.997,14.558,True)
                    if i==6 and d==1 or i==2 and d==-1:
                        strip(s,r*d-max(d,0)*55,r*d-min(d,0)*55,5.752,8.783,"band2",-.063)
                        end_wedge(s,d*(r-55),d*(r-81),5.752,8.783,False)
            if i==4:
                for j in range(13):
                    x0=j*77.32-458.34
                    strip(s,x0-21.992,x0+21.992,11.02,14.548,"band3",-.052)
                    for k in range(-7,8):
                        box(s,"dark-aluminium",(x0+3*k,-.073,12.784),(.072,.077,3.57))
        for j,(z,t) in enumerate([(14.558,17.824),(17.824,21.117),(21.117,H)]):
            jointed_wall(s,length,z,t,[],i+j*2)
        finish(s,"unitised-"+p["part"],p)
        if i==0:entrance(p)
        if i==6:receiving(p)

def fenced(s,a,b,h=1.109,key="guard"):
    a,b=Vector(a),Vector(b)
    lift=Vector((0,0,h))
    for t in (1,.51):
        rod(s,key,a+lift*t,b+lift*t,.029,10)
    for t in circle(0,1,ceil((a-b).length/1.689)):
        p=a.lerp(b,t)
        box(s,"anodised",p+Vector((0,0,.046)),(.19,.19,.086))
        rod(s,key,p,p+lift,.035,9)

def entrance(parent):
    s=skin()
    # The early west opening, before the later visitor pavilion. Offset
    # vestibule, two accessible door sets and a slatted ceiling reveal.
    rect(s,"mask",-13.38,.64,.151,13.38,.833,5.745)
    rect(s,"cap",-13.44,-2.26,4.36,13.44,.32,4.59)
    rect(s,"dark-aluminium",-13.48,-2.281,4.462,13.47,-2.248,4.57)
    rect(s,"granite",-20.416,-6.17,0,20.416,.54,.136)
    for k in range(-7,8):
        box(s,"grout",(k*2.69,-2.8,.135),(.023,6.38,.011))
    for y in [-1.26,-2.94,-4.56]:
        box(s,"grout",(0,y,.135),(40.76,.023,.011))
    for i in range(82):
        x=(i-40.5)*.3232
        box(s,"sill",(x,-1.13,4.315),(.074,2.041,.09))
        if i%9==4:drum(s,"fixture",.122,4.231,4.329,20,(x,-1.32,0))
    for i in range(-9,9):
        x=(i+.5)*1.475
        y=.012 if i in (-6,-5,-4,-3,2,3,4,5) else -.066
        box(s,"open-door",(x,y,2.71),(1.459,.036,5.14))
        box(s,"dark-aluminium",(x-.73,y-.008,2.71),(.084,.16,5.14))
        if y>0:
            for z in (.178,2.913):
                box(s,"sill",(x,-.022,z),(1.46,.136,.078))
            tx=x+.602*(1 if i%2==0 else -1)
            rod(s,"chrome",(tx,-.19,.76),(tx,-.19,2.1),.029,12)
            for z in (.84,1.995):
                rod(s,"sill",(tx,-.05,z),(tx,-.19,z),.026,9)
        else:
            box(s,"frit",(x,y-.033,2.888),(1.45,.096,.065))
    for x in (-13.24,-2.88,2.88,13.24):
        box(s,"dark-aluminium",(x,-1.861,2.235),(.259,.301,4.214),0,.025)
        box(s,"sill",(x,-1.861,.261),(.31,.352,.25),0,.038)
    # Original cut-metal wordmark on the early glazing header.
    strokes=[[[(-1,1),(1,1)],[(0,.55),(0,-1)]],
             [[(-1,1),(1,1)],[(-1,0),(.79,0)],[(-1,-1),(1,-1)]],
             [[(1,1),(-1,1),(-1,0),(1,0),(1,-1),(-1,-1)]],
             [[(-1,1),(-1,-1),(1,-1)]],
             [[(-1,1),(1,1)],[(-1,-1),(-1,.195),(1,.195),(1,-1)]]]
    for j,glyph in enumerate(strokes):
        for path in glyph:
            for (x,z),(u,v) in zip(path,path[1:]):
                beam(s,"laminate",((j-2)*1.89+x*.663,-.322,5.16+z*.354),
                     ((j-2)*1.89+u*.663,-.322,5.16+v*.354),.116,.049,(0,1,0))
    for j in range(-7,8):
        if j in [-3,3]:continue
        x=j*2.405
        drum(s,"anodised",.117,.137,1.047,22,(x,-4.74,0),.022)
        drum(s,"chrome",.12,.961,1.008,22,(x,-4.74,0))
    for d in [-1,1]:
        box(s,"channel",(d*17.8,-1.632,.253),(3.244,2.391,.262))
        box(s,"sealant",(d*17.8,-1.632,.387),(3.352,2.404,.061))
        box(s,"understory",(d*17.8,-1.632,.436),(3.185,2.216,.063))
        stream=[3187+d]
        for i in range(22):
            crown(s,(d*17.8+sample(stream,-1.23,1.23),sample(stream,-2.31,-.94),.811),
                  (.431,.392,.502),i%5,stream)
    finish(s,"west-vestibule",parent,(131,0,0))

def receiving(parent):
    s=skin()
    # A pair of platforms outside the upper openings in the north wall.
    for j,(x,y,w,z) in enumerate([(-71.2,-6.31,6.046,8.863),(4.31,-5.492,7.415,7.047)]):
        a,b=x-w/2,x+w/2
        rect(s,"slate",a,2*y,z-.463,b,.064,z)
        for k in range(8):
            p=(k+.5)/8
            box(s,"threshold",(a+w*p,y,z+.018),(w/8-.034,-2*y,.036))
        for xx in (a+.122,b-.122):
            for yy in [.0,2*y+.15,y]:
                box(s,"dark-aluminium",(xx,yy,z*.5),(.247,.249,z))
                box(s,"granite",(xx,yy,.253),(.78,.745,.506),0,.029)
                for d in [-1,1]:
                    box(s,"flashing",(xx+.121*d,yy,z*.5),(.038,.334,z-.12))
            for yy in (2*y,y):
                for d in [-1,1]:
                    beam(s,"sill",(xx,yy,.54 if d==1 else z-.44),
                         (xx,yy-y,z-.44 if d==1 else .54),.169,.164)
            fenced(s,(xx,2*y,z),(xx,-.282,z))
        for yy in (2*y,y):
            beam(s,"channel",(a,yy,.758),(b,yy,z-.051),.208,.14)
        rect(s,"louvres",x-2.136,-.053,z,x+2.136,.091,z+4.284)
        for u in range(15):
            box(s,"sill",(x,-.095,z+.21+u*.268),(4.181,.079,.048))
        rect(s,"shade",a,2*y-.11,z-.66,b,2*y,z-.045)
    finish(s,"north-upper-receiving",parent)

def cooler(parent):
    s=skin()
    for i in (-1,1):
        box(s,"channel",(0,.99*i,.296),(10.51,.233,.315))
        for j in [-4,-1,1,4]:
            box(s,"gasket",(j,i*.99,.076),(.564,.474,.151))
    box(s,"louvres",(0,0,1.552),(10.156,2.491,2.243),0,.067)
    for d in [-1,1]:
        for j in range(18):
            box(s,"slats",(0,d*1.257,.644+j*.097),(10.07,.107,.056),0,0,.332*d)
        for j in range(6):
            x=(j-2.5)*2.006
            box(s,"cladding",(x,d*1.288,1.559),(.117,.136,2.211))
        box(s,"cap",(0,1.289*d,2.606),(10.24,.151,.167))
        box(s,"cladding",(5.103*d,0,1.529),(.127,2.64,2.264))
    box(s,"shade",(0,0,2.691),(10.121,2.48,.043))
    for j in range(5):
        x=(j-2)*2.013
        drum(s,"gasket",.924,2.693,2.773,40,(x,0,0))
        drum(s,"anodised",.222,2.775,2.921,26,(x,0,0),.028)
        for i in range(8):
            a=i*pi/4
            rows=[]
            for r in (.171,.46,.73,.875):
                b=a+.41*r
                rows.append([(x+r*cos(b+q),r*sin(b+q),2.787+.1*r+q*.114) for q in [-.233,0,.18]])
            loft(s,"zinc",rows,closed=False,smooth=True)
        for k in range(5):
            ring(s,"slats",.36+k*.137,2.947,.014,36,5,(x,0,0))
        for k in range(5):
            box(s,"dark-aluminium",(x,0,2.954),(1.88,.019,.022),k*pi/5)
        ring(s,"anodised",.951,2.844,.061,42,7,(x,0,0))
    return finish(s,"five-fan-chiller",parent)

def stack(parent):
    s=skin()
    box(s,"carrier",(0,0,.19),(1.76,1.76,.38),0,.034)
    drum(s,"anodised",.646,.378,1.42,32)
    ring(s,"flashing",.652,1.29,.061,32,8)
    turn(s,"steel",[(.643,1.411),(.489,2.013),(.489,6.24)],32)
    turn(s,"shade",[(.443,6.239),(.443,1.866)],32)
    drum(s,"seal",.476,1.661,1.837,26)
    for z in (2.002,4.311,6.182):
        ring(s,"anodised",.49,z,.042,28,8)
    ring(s,"sill",.465,6.246,.029,32,8)
    for j in range(4):
        a=j*pi/2
        box(s,"slats",radial(a,.571,.96),(.696,.111,.847),a)
        rod(s,"zinc",(0,0,4.269),radial(a,2.42,.1),.019,6)
    return finish(s,"paint-shop-vent",parent)

def cowl(parent):
    s=skin()
    box(s,"channel",(0,0,.116),(1.316,1.316,.232),0,.044)
    drum(s,"slats",.459,.232,1.163,22,(0,0,0),.041)
    for d in [-1,1]:
        box(s,"zinc",(0,.45*d,1.262),(.063,.066,.651))
    turn(s,"steel",[(.543,1.532),(.673,1.417),(.681,1.505),(.112,1.724),(0,1.725)],22)
    ring(s,"gasket",.46,1.185,.031,24,7)
    return finish(s,"weather-hood",parent)

def rooftop(parent):
    engines=node("process-equipment",parent)
    chill=cooler(engines)
    first=True
    s=skin()
    for j,(x,y,n,m,angle) in enumerate([
        (-543,-116,2,4,pi/2),(-334,92,2,3,0),(-424,104,2,2,pi/2),
        (-520,-68,1,2,0),(22,112,4,2,pi/2),(337,109,3,2,pi/2),
        (421,-139,2,1,0)]):
        for i in range(n):
            for k in range(m):
                u=x+((i-(n-1)/2)*13.374 if not angle else (k-(m-1)/2)*6.62)
                v=y+((k-(m-1)/2)*6.62 if not angle else (i-(n-1)/2)*13.374)
                if first:
                    chill.location=(u,v,Z)
                    chill.rotation_euler.z=angle
                    first=False
                else:repeat(chill,engines,(u,v,Z),angle)
                box(s,"channel",(u,v,Z+.042),(11.561,3.673,.083),angle)
                for d in (-1,1):
                    def tube_spot(a,b,z):
                        dx,dy,_=radial(angle,-b,z,a)
                        return (u+dx,v+dy,Z+z)
                    pipe(s,"sill",[tube_spot(-5.18,.48*d,1.406),tube_spot(-5.87,.48*d,1.406),
                      tube_spot(-5.87,.48*d,.428),tube_spot(-5.87,2.026*d,.428),
                      tube_spot(5.77,2.026*d,.428),tube_spot(5.77,2.026*d,.074)],.114,10)
                    for e in range(-5,6,2):
                        p=tube_spot(e,2.026*d,.19)
                        box(s,"carrier",p,(.14,.64,.38),angle)
        if angle:
            for d in [-1,1]:
                for z in [.335,.685]:
                    t=y+n*6.756*d
                    rod(s,"conduit",(x-(m+1)*3.28,t,Z+z),(x+(m+1)*3.28,t,Z+z),.116,9)
                for k in range(m+1):
                    box(s,"slate",(x+(k-m/2)*6.56,t,Z+.242),(.31,.512,.484))
    for j,(x,y,n) in enumerate([(-441,115,4),(-418,128,2),(-286,88,3),(-381,104,2),(107,94,2),
                                (322,90,4),(384,132,3),(424,123,2)]):
        for k in range(n):
            pt=(x+k*3.612,y,Z)
            if not j and not k:
                vent=stack(engines)
                vent.location=pt
            else:repeat(vent,engines,pt)
    # Banks of dark clerestories and the north-end louvered walkway.
    for y in [81.5,99.3]:
        for k in range(9):
            x=-266.6+k*13.769
            box(s,"flashing",(x,y,Z+.361),(11.224,3.85,.724))
            box(s,"mask",(x,y,Z+.774),(11.027,3.73,.109))
            for e in range(6):
                box(s,"vision",(x+(e-2.5)*1.795,y,Z+.842),(1.738,3.616,.093))
            for d in [-1,1]:
                fenced(s,(x-5.508,y+2.21*d,Z),(x+5.508,y+2.21*d,Z),1.023,"sill")
    stream=[5167]
    hood=None
    for i in range(235):
        x=sample(stream,-534,534)
        y=sample(stream,85,142) if i%2 else sample(stream,-150,-105)
        if any(a<x<b for a,b in [(-561,-490),(-460,-363),(-320,-119),(-4,44),(299,459)]):continue
        size=sample(stream,.773,1.41)
        if hood is None:
            hood=cowl(engines)
            hood.location=(x,y,Z)
        else:repeat(hood,engines,(x,y,Z),0,size)
    for j in range(3):
        for k in range(7):
            repeat(hood,engines,(-491+j*5.778,74.27+8.44*k,Z))
    for j in range(6):
        for k in range(4):
            repeat(hood,engines,(-524.77+j*3.552,87.76+6.84*k,Z))
    # Sheet-metal plenums with reinforcing beads and inspection hatches.
    for x,y,length in [(-502,39,29),(-411,41,30),(-391,83,89),(-184,119,94),(-217,-121,57),
                       (92,-115,83),(251,108,51),(432,98,88),(490,-112,77)]:
        box(s,"cladding",(x,y,Z+.782),(length,1.462,1.527))
        for k in range(ceil(length/2.1)):
            u=x-length*.5+.95+2.065*k
            box(s,"zinc",(u,y,Z+.808),(.056,1.578,1.559))
            if k%5==0:
                box(s,"channel",(u+.976,y,Z+1.594),(1.63,1.08,.106))
                box(s,"sill",(u+.976,y,Z+1.658),(1.547,1.016,.059))
    finish(s,"supply-returns-and-cable-trays",engines)

def build(root):
    palette()
    root["year"]=2022
    root["productionLength"]=L*2
    root["nominalWallHeight"]=H
    root["reconstructedWidth"]=2*W
    root["inferredCornerCut"]=CUT
    root["envelopeVolumeFt3"]=round((4*W*L-2*CUT**2)*H/FT**3)
    shell(root)
    walls(root)
    solar(root)
    rooftop(root)
