"""Oriental Pearl TV Tower. Z in metres. The forward brace faces -Y.
The observed floor bands and cladding pitches are distinct from the
diameters and centre elevations of the primary steel spheres.
"""
PX=16/sqrt(3)
LOW=93.
HIGH=272.5
JUNCTION=43.33
BRACE=(LOW-JUNCTION)/sqrt(3)
PITCH=22.45
THREE=[0,tau/3,2*tau/3]
LINKS=[118.65+i*PITCH for i in range(6)]

def palette():
    finishes.update({
        "plinth-stone":("ada6a4",.154,.621),
        "concrete":("aaa59e",.055,.625),"formwork":("aca7a3",.027,.649),
        "band-joint":("867f79",.091,.621),"dust":("aba59e",.091,.549),
        "shell":("bebeba",.291,.439),"alloy":("c1c0c1",.539,.337),
        "panel":("bbbcb9",.294,.432),"tiling":("cbc9c4",.249,.441),
        "shell-line":("77797b",.398,.384),"fluted":("ded6c3",.513,.312),
        "rail":("d5d2c7",.713,.195),"profile":("463a41",.571,.336),
        "open":("221d27",.212,.556),"anti-glare":("302637",.431,.315),
        "cutoff":("192027",.124,.316),"pewter":("999797",.71,.216),
        "pod":("ccd0ce",.602,.223),"infra-red":("6b0c28",.462,.154),
        "sill":("b88f85",.451,.29),"anodized":("d1c8bb",.794,.232),
        "window":("344455",.641,.137),"weather":("a69f98",.521,.426),
        "red-oxide":("914d46",.346,.44),"pavers":("ad9995",.094,.596),
        "flagstone":("d0c9c3",.044,.609),"landscape":("495936",.021,.739),
        "stainless-bolt":("dad5ca",.817,.273),"cap":("dad8d2",.124,.447),"throat":("4e535d",.438,.281),
    })
    for i,key in enumerate(["8e244c","962d56","82224d","a1335c","a73665","712442","852951",
                            "671d3e","572644","632648","90294b","75335a","64213e","7f2a53"]):
        paint("ruby"+str(i),key,.515,.142)
    paint("deck-glass","9db6bc",.654,.137,.387)
    paint("canopy-pane","5b8f94",.561,.173,.645)
    paint("hotel-glass","741c40",.583,.169)
    paint("transom","ad565d",.453,.231)
    paint("lens","ffddbd",.152,.257,light=.22)
    paint("safety","dd1c2d",.411,.231,light=.651)

def angles(n,a=0):
    return [a+i*tau/n for i in range(n)]

def rz(z,c,r):
    return sqrt(max(0,r*r-(z-c)**2))

def p3(q,z):
    return (q[0],q[1],z)

def annular(s,key,r,z,h,n=128):
    turn(s,key,[(r,z-h/2),(r,z+h/2)],n)

def point(u,c,r,h,extra=0):
    return Vector(radial(u,rz(h,c,r)*(1+extra/r),c+(h-c)*(1+extra/r)))

def spheres(parent):
    for c,r,index in [(LOW,25,0),(HIGH,22.5,1)]:
        group=node("lower-pearl" if index==0 else "upper-pearl",parent,diameter=2*r,center=c)
        sides(group,c,r,index)
        observation(group,index,c,r)
        triangulated(group,c,r,index)

def sides(group,c,r,index):
    # Longitudinal aluminium-honeycomb panel joints and circular red ports.
    shell=skin()
    detail=skin()
    mounts=skin()
    if index==0:
        regions=[(68,83.706,11),(101.028,118,12)]
    else:
        regions=[(250.,258.838,9),(293.15,295.,3)]
    for lo,hi,rows in regions:
        b,t=asin((lo-c)/r),asin((hi-c)/r)
        sampled=circle(b,t,rows*4)
        turn(shell,"panel" if lo<=c else "tiling",[(r*cos(a),c+r*sin(a)) for a in sampled],216)
        for a in sampled[4:-3:4]:
            annular(shell,"shell-line",(r+.016)*cos(a),c+(r+.016)*sin(a),.027*max(.462,cos(a)),216)
        for i,a in enumerate(angles(108)):
            # Reduce the seam count as the panels converge at a pole.
            panels=[]
            for j,phi in enumerate(sampled[::2]):
                rho=r*cos(phi)
                if rho<3 or (rho<8 and i%3) or (rho<14 and i%2):continue
                panels.append(radial(a,rho+.004,c+r*sin(phi)))
            if len(panels)>1:tube(shell,"shell-line",panels,.013,5,False)
    if index==0:
        for a in angles(36,tau/216):
            v=point(a,c,r,79.82)
            n=(v-Vector((0,0,c))).normalized()
            rod(detail,"shell-line",v-n*.069,v+n*.039,.762,36)
            rod(detail,"rail",v+n*.037,v+n*.059,.712,36)
            rod(detail,"infra-red",v+n*.058,v+n*.068,.657,36)
            p=point(a,c,r,105.903)
            axis=(p-Vector((0,0,c))).normalized()
            rod(mounts,"weather",p-axis*.138,p+axis*.095,.483,20)
            box(mounts,"throat",p+axis*.246,(1.168,.353,.488),a,.034,.412)
            for j in [-1,1]:
                k=p+axis*.441+Vector((cos(a),sin(a),0))*j*.279
                rod(mounts,"shell-line",k-axis*.17,k+axis*.281,.228,14)
                rod(mounts,"lens",k+axis*.267,k+axis*.302,.19,14)
        finish(detail,"thirty-six-round-ports",group)
        finish(mounts,"hooded-floodlights",group)
    else:
        for a in angles(36):
            plate(detail,"weather",a,18.518,258.407,.348,.629,.954,.051)
            rod(detail,"steel",radial(a,17.833,257.702),radial(a,19.995,258.674),.067,10)
            plate(detail,"profile",a,19.614,258.398,.823,.217,.448,.016)
        finish(detail,"sloped-viewing-deck-brackets",group)
    finish(shell,"aluminium-petal-shell",group)

def triangulated(group,c,r,index):
    # A steel diagrid, with four smaller triangular glass lites inside
    # each main bay. Rows interlock at the half-module.
    s=skin()
    frame=skin()
    little=skin()
    seeds=[45667+index*8464]
    bands=[[83.706,87.022,90.469],[94.116,97.614,101.028]] if not index else [
        [263.18,266.6,270.0,273.4,276.72,279.81,282.54,285.18,287.65,289.768,291.52,293.15]]
    for lines in bands:
        old=None
        for j,h in enumerate(lines):
            row=[point(a,c,r,h) for a in angles(36,.5*j*tau/36)]
            for i,p in enumerate(row):
                q=row[(i+1)%36]
                rod(frame,"anodized",p,q,.081 if not index else .068,10)
                n=(p-Vector((0,0,c))).normalized()
                rod(frame,"rail",p-n*.207,p+n*.142,.19,12)
                rod(frame,"pewter",p+n*.127,p+n*.19,.126,10)
                rod(frame,"stainless-bolt",p+n*.182,p+n*.231,.064,6)
                if old:
                    u,v=old[i],old[(i+1)%36]
                    for t in [u,v]:rod(frame,"fluted",t,p,.079 if not index else .068,10)
                    for a,b,d in [(u,v,p),(v,q,p)]:
                        def split(t,w):
                            m=(t+w)*.5
                            return m+(m-Vector((0,0,c))).normalized()*.025
                        sl,sm,sn=split(a,b),split(b,d),split(d,a)
                        for k,f in enumerate([(a,sl,sn),(sl,b,sm),(sn,sm,d),(sl,sm,sn)]):
                            if index and j==1 and ((i+j)%11 or k==3):key="window"
                            elif index and j in [6,7] and ((j==6 and f[0].z>278.23) or (j==7 and f[1].z<281.447)):
                                key="transom"
                            elif index:
                                key="ruby"+str(int(sample(seeds,6,14)))
                            elif not index and j==1 and h<90 and i%32>=16:
                                key="ruby"+str(int(sample(seeds,5,11)))
                            else:key="ruby"+str(int(sample(seeds,0,7)))
                            solid(s,key,f)
                        for t,w in [(sl,sm),(sm,sn),(sn,sl)]:
                            rod(little,"sill",t,w,.027,6)
            old=row
        for h in [lines[0],lines[-1]]:
            ring(frame,"rail",rz(h,c,r),h,.077,108,8)
    finish(s,"ruby-triangles",group)
    finish(frame,"chord-grid-and-node-caps",group)
    finish(little,"secondary-glazing-bars",group)

def rail(s,rad,h,n,arc=None,height=1.172):
    a,b=arc or (0,tau)
    for phi in circle(a,b,n)[:n+(1 if arc else 0)]:
        rod(s,"steel",radial(phi,rad,h),radial(phi,rad,h+height),.039,8)
    for z in [.077,height*.47,height]:
        ring(s,"rail",rad,h+z,.043 if z==height else .027,n*2,8,arc=arc)

def observation(group,index,c,r):
    s=skin()
    g=skin()
    f=skin()
    if index:
        z,t=258.823,261.201
        ri,ro=17.788,20.096
    else:
        z,t=90.381,94.159
        ri,ro=22.892,24.752
    # Core-side glazing, open balcony and separate parapet.
    drum(s,"open",ri-1.749,z-.176,t+.291,144)
    turn(s,"weather",[(ri-1.913,z-.197),(ro+.082,z-.197),(ro+.082,z+.123),(ri-1.87,z+.123)],180)
    turn(s,"alloy",[(ri-2,t-.125),(ro,t-.125),(ro+.133,t+.023),(ri-2,t+.093)],180)
    if index:
        turn(s,"alloy",[(ro-.18,t-.1),(ro+.213,t+.144),(rz(263.18,c,r),263.18)],180)
    for j,a in enumerate(angles(144)):
        b=a+tau/144
        p=radial(a,ri,z+.11)
        q=radial(b,ri,z+.11)
        key="window" if index else "hotel-glass"
        solid(g,key,[p,q,p3(q,t),p3(p,t)])
        plate(s,"profile",a,ri,(t+z)*.5,.069,t-z,.138)
        along_r=ro-.173
        a1=radial(a,along_r,z+.119)
        b1=radial(b,along_r,z+.119)
        solid(g,"deck-glass",[a1,b1,p3(b1,z+1.441),p3(a1,z+1.441)])
        if j%2==0:
            plate(f,"stainless-bolt",a,ro-.246,(t+z)*.5,.115,t-z,.173)
            beam(f,"profile",radial(a,ri,z+.261),radial(a,ro-.194,z+.199),.063,.151)
        if j%4==0:
            drum(f,"throat",.243,z+.093,t,16,radial(a,ri+.471,0))
            plate(f,"lens",a,ri+1.059,t-.161,.48,.054,.239)
    rail(f,ro-.148,z+.098,72,height=1.359)
    for h in [z+.197,t-.167]:
        ring(f,"rail",ro,h,.057,180,8)
    finish(s,"circular-viewing-deck",group)
    finish(g,"observation-windows",group)
    finish(f,"handrail-and-lighting",group)

def main_shafts(parent):
    group=node("tripod-and-crossheads",parent)
    v=skin()
    for j in range(92):
        lo=286*j/92
        hi=286*(j+1)/92
        drum_shell=[(4.5,lo),(4.5,hi)]
        turn(v,"formwork" if j%7 in [2,3] else "concrete",drum_shell,72)
        annular(v,"band-joint",4.504,lo+.024,.031,72)
    for a in angles(18):
        for start,end in [(12,69),(113,255)]:
            plate(v,"dust",a,4.493,(start+end)*.5,.022,end-start,.033)
    src=finish(v,"nine-metre-shaft",group,radial(pi/3,PX,0),diameter=9)
    for a in THREE[1:]:repeat(src,group,radial(pi/3+a,PX,0),a)
    s=skin()
    f=skin()
    for a in THREE:
        toe=radial(a,(LOW-1.934)/sqrt(3),1.934)
        tip=radial(a,6.67,LOW-sqrt(3)*6.67)
        v=Vector(toe)
        t=Vector(tip)
        path=[v.lerp(t,j/40) for j in range(41)]
        tube(s,"concrete",path,3.5,56)
        pt=radial(a,BRACE,JUNCTION)
        drum(s,"plinth-stone",4.772,0,2.672,48,radial(a,LOW/sqrt(3),0),.187)
        drum(s,"dust",4.984,1.938,2.789,48,radial(a,LOW/sqrt(3),0),.081)
        # Secondary strut branches off below the silver lower pearl.
        root=radial(a,4.55,9.434)
        line=[Vector(root).lerp(Vector(pt),j/17) for j in range(18)]
        tube(s,"formwork",line,1.875,36)
        for pts,r in [(path,3.511),(line,1.884)]:
            normal=(pts[1]-pts[0]).normalized()
            for p in pts[1:-1]:
                rod(f,"band-joint",p-normal*.014,p+normal*.014,r,36)
        # Horizontal bracket near the foot of the central well.
        for k in [-1,1]:
            u=radial(a+k*pi/3,PX,12.743)
            beam(f,"dust",u,radial(a,5.174,12.743),2.061,3.421)
        rod(s,"concrete",radial(a,3.57,42.983),radial(a,4.57,43.342),2.087,16)
    finish(s,"raking-and-secondary-shafts",group,diameter=7,slope=60)
    finish(f,"construction-lifts-and-bases",group)
    s=skin()
    drum(s,"dust",4.356,.257,28,84)
    drum(s,"throat",4.186,28,71.77,84)
    for a in angles(42):
        plate(s,"pewter",a,4.258,50.097,.105,45.202,.121)
    for z in circle(30,68,21):ring(s,"rail",4.263,z,.039,54,7)
    for z in [28.1,67.241]:
        ring(s,"anodized",4.265,z,.172,84,9)
    drum(s,"alloy",4.281,69.321,118.36,54)
    finish(s,"vertical-glazed-lift-well",group)
    branch=skin()
    small=skin()
    posts=skin()
    # The three Y-shaped crossheads repeat every 120 degrees, at
    # seven elevations. Only the upper five intermediate levels carry pods.
    for j,h in enumerate([43.262]+LINKS):
        for a in THREE:
            length=7.192
            if j==0:
                plate(branch,"concrete",a,5.811,h,10.571,6.,2.111,.124)
            else:
                for k in [-1,1]:
                    plate(branch,"formwork",a,6.807,h+2.029*k,8.761,1.94,2.438,.038)
                    for l in range(8):
                        plate(branch,"dust",a,8.038,h+2.029*k,.018,1.742,.031,dx=(l-3.5)*.986)
                plate(posts,"hotel-glass" if j%2==1 else "window",a,7.942,h,8.713,2.143,.104)
                for l in range(10):
                    plate(posts,"profile",a,8.015,h,.047,2.205,.071,dx=(l-4.5)*.952)
                for z in [h+1.031,h-1.031]:
                    plate(posts,"profile",a,8.049,z,9.006,.197,.164)
                plate(branch,"dust",a,6.877,h+3.092,9.025,.252,2.51,.013)
                plate(posts,"rail",a,7.973,h+3.805,8.895,.071,.077)
                for l in range(9):
                    plate(posts,"flashing",a,7.976,h+3.437,.056,.745,.067,dx=(l-4)*1.073)
            for side in [-1,1]:
                end=radial(a,PX/2,h,side*length)
                start=radial(a,6.811,h,side*3.312)
                for delta in [-1.125,1.125]:
                    p=radial(a,6.813+delta,h,side*3.073)
                    beam(branch,"formwork",p,end,1.174,5.986)
                    if j>0:
                        beam(posts,"hotel-glass",p,end,1.213,1.964)
                plate(branch,"dust",a,7.498,h,1.06,6.121,1.312,.047,side*4.116)
                plate(branch,"hotel-glass" if j else "dust",a,8.173,h,1.05,2.102,.049,dx=side*4.116)
                beam(branch,"concrete",radial(a,5.119,h,side*3.472),end,1.638,5.993)
            if j>0:
                p,q=radial(a,7.214,h+2.611,-4.276),radial(a,7.214,h+2.611,4.276)
                beam(posts,"pewter",p,q,.179,.173)
        if j>0:
            drum(branch,"dust",6.119,h-3,h+2.953,54)
    finish(branch,"seven-levels-of-forked-beams",group)
    finish(posts,"sky-hotel-windows-and-rails",group)
    def metal_ball(s,r,nu,nv):
        turn(s,"pod",[(r*cos(a),r*sin(a)) for a in circle(-pi/2,pi/2,nv*4)],nu*3)
        for i,a in enumerate(angles(nu)):
            path=[radial(a,r*cos(b),r*sin(b)) for b in circle(-1.482,1.482,nv*2)]
            tube(s,"shell-line",path,.019,5,False)
        for phi in circle(-pi/2,pi/2,nv)[1:-1]:
            ring(s,"seam",r*cos(phi),r*sin(phi),.023,nu*2,5)
        ring(s,"rail",r,0,.039,nu*2,7)
    metal_ball(small,5.214,30,12)
    core=finish(small,"shaft-junction-pearl",group,radial(0,BRACE,JUNCTION))
    for a in THREE[1:]:
        repeat(core,group,radial(a,BRACE,JUNCTION),a)
    pod=skin()
    metal_ball(pod,6,36,14)
    for h in [-3.217,3.217]:
        ring(pod,"alloy",5.085,h,.092,54,8)
    cabin=finish(pod,"sky-hotel-pearl",group,(0,0,LINKS[1]),diameter=12)
    for z in LINKS[2:]:
        repeat(cabin,group,(0,0,z))

def communications(parent):
    group=node("antenna-and-space-capsule",parent)
    body=skin()
    cap=skin()
    mast=skin()
    gear=skin()
    # Transition from the three column upper shell to the central shaft.
    turn(body,"concrete",[(5.674,291.512),(5.422,294.814),(4.381,307.561),(3.964,336.551)],120)
    for z in circle(296,306,6):
        annular(body,"dust",5.422-.082*(z-294.814)+.022,z,.053,108)
    for i in range(15):
        z=307.491+i*1.851
        t=z+1.851
        for j,a in enumerate(angles(20)):
            b=a+tau/20
            p,q,x,y=[radial(u,4.61,h) for u,h in [(a,z),(b,z),(b,t),(a,t)]]
            rod(gear,"alloy",p,y,.08,9)
            rod(gear,"flashing",p,q,.088,9)
            rod(gear,"shell-line",p,x,.057,7)
            rod(gear,"pewter",y,q,.056,7)
            if j%2==0:
                for h in [z+.512,t-.471]:
                    plate(gear,"rail",a,4.697,h,.577,.103,.771)
                    plate(gear,"weather",a,5.122,h,.791,.51,.121,.024)
            elif j%5==0:
                plate(gear,"profile",a,4.774,z+.842,.24,1.913,.49)
    # Two radial steel combs visible below and above the capsule.
    for z,r in [(306.471,4.964),(350.242,5.311)]:
        annulus(gear,"shell",2.025,r,z-.174,z+.08,96)
        ring(gear,"rail",r,z-.079,.102,96,8)
        rail(gear,r-.111,z+.18,36,height=.975)
        for a in angles(64):
            rod(gear,"pewter",radial(a,r-.533,z),radial(a,r+2.043,z+.933),.049,8)
            rod(gear,"shell-line",radial(a,r-.733,z-.622),radial(a,r+.583,z+.389),.032,7)
    finish(body,"central-cylinder",group)
    finish(gear,"communications-array-and-radial-combs",group)
    for lo,hi in [(334.001,338.19),(345.76,349.995)]:
        a,b=[asin((z-342)/8) for z in (lo,hi)]
        turn(cap,"tiling",[(8*cos(m),342+8*sin(m)) for m in circle(a,b,22)],96)
        for u in angles(48):
            path=[radial(u,8*cos(m),342+8*sin(m)) for m in circle(a,b,20)]
            tube(cap,"shell-line",path,.019,5,False)
    for j in range(6):
        z=338.19+7.57*j/6
        t=338.19+7.57*(j+1)/6
        for i,u in enumerate(angles(24)):
            p,q,v,w=[point(phi,342,8,h) for phi,h in [(u,z),(u+tau/24,z),(u+tau/24,t),(u,t)]]
            key="window" if j in (2,4) else "ruby"+str((j+i//4)%7)
            solid(cap,key,[p,q,v,w])
            beam(cap,"alloy",p,w,.094,.108)
            beam(cap,"rail",p,q,.091,.115)
    for z in [338.193,345.762]:
        ring(cap,"rail",rz(z,342,8),z,.108,96,8)
    drum(cap,"throat",3.69,347.706,352.247,48)
    drum(cap,"shell",4.623,348.532,350.27,64,bevel=.122)
    drum(cap,"alloy",4.621,350.262,351.1,72)
    for u in angles(36):
        plate(cap,"window",u,4.61,349.927,.748,.442,.096)
    finish(cap,"space-capsule",group,visitorLevel=351)
    # Multi-tier lattice, offset maintenance platforms and transmitter panels.
    for z,t,ro,ri,n,rows in [(351.01,381.276,2.783,2.418,4,14),(381.276,412.032,1.657,1.258,4,17),
                             (412.032,430.217,1.169,1.043,4,11),(430.217,447.4,1.021,.891,4,11),
                             (447.4,464.8,.84,.714,4,11)]:
        drum(mast,"throat" if z<410 else "weather",ri*.477,z,t,n*4)
        for i in range(rows):
            h,k=z+(t-z)*i/rows,z+(t-z)*(i+1)/rows
            r=ro+(ri-ro)*i/rows
            R=ro+(ri-ro)*(i+1)/rows
            col="red-oxide" if h<361 and i<3 else "shell-line"
            for a in angles(n,pi/4):
                b=a+tau/n
                p,q,v,w=radial(a,r,h),radial(b,r,h),radial(b,R,k),radial(a,R,k)
                rod(mast,col,p,q,.054 if z>411 else .098,9)
                rod(mast,"rail",p,w,.081 if z>411 else .118,10)
                rod(mast,col,p,v,.042 if z>411 else .064,8)
                rod(mast,col,w,q,.042 if z>411 else .064,8)
                mid=a+pi/4
                if z>=411:
                    plate(mast,"dust",mid,.718*r+.063,(h+k)*.5,.955*r,(k-h)*.944,.109,.031)
                    for sign in [-1,1]:
                        plate(mast,"flashing",mid,.799*r+.084,(h+k)*.5,.056,k-h,.041,dx=sign*.378*r)
                elif z<=381:
                    plate(mast,"red-oxide" if i<2 else "alloy",mid,r*.771,h+.954,r*.722,1.861,.141)
                    for d in [-.712,.712]:
                        plate(mast,"pewter",mid,r*.811,h+.971,.139,1.646,.547,dx=d)
                        plate(mast,"steel",mid,r*.811+.283,h+.871,.366,.629,.09,dx=d)
    for z,r in [(381.285,3.168),(412.064,2.782)]:
        if z<390:
            box(mast,"throat",(0,0,z-.354),(6.786,6.786,.733),bevel=.097)
            for a in angles(4):
                for j in range(8):
                    plate(mast,"rail",a,r+.162,z+.476,.063,1.213,.067,dx=(j-3.5)*.948)
                for d in [.067,.638,1.069]:plate(mast,"rail",a,r+.166,z+d,6.791,.062,.063)
        else:
            drum(mast,"weather",r,z-.312,z+.028,48,origin,.087)
            rail(mast,r-.061,z+.026,24)
        for a in angles(12):
            rod(mast,"steel",radial(a,r*.417,z-2.53),radial(a,r,z-.223),.079,8)
            if a%(tau/4)<.1:
                drum(mast,"safety",.109,z+1.089,z+1.348,12,radial(a,r,0),.052)
    drum(mast,"rail",.354,464.614,465.182,18)
    for a in angles(4):
        rod(mast,"rail",radial(a,.711,464.71),radial(a,.209,467.193),.061,8)
    drum(mast,"anodized",.088,465.09,468,14)
    drum(mast,"safety",.131,467.424,467.626,16)
    finish(mast,"broadcast-lattice-and-lightning-tip",group,tip=468)

ENTRY=4.43

def paving(group):
    # The large circular podium is buried under a series of landscaped
    # roofs. Split the perimeter steps around the planted sectors.
    s=skin()
    f=skin()
    g=skin()
    seed=[232912]
    drum(s,"plinth-stone",79.2,0,.23,252,bevel=.082)
    drum(s,"flagstone",68.029,.19,ENTRY,240,bevel=.121)
    for i in range(27):
        ri=67.77+(26-i)*.398
        h=.23+(i+1)*(ENTRY-.23)/27
        annulus(s,"flagstone",ri,ri+.463,h-.198,h,270)
        annulus(s,"dust",ri+.392,ri+.443,h,h+.003,270)
    for r in [30.56,36.094,42.751,47.361,53.332,57.277,62.331,65,66.419]:
        annulus(f,"pavers",r,r+.279,ENTRY+.001,ENTRY+.019,216)
    for a in angles(126):
        beam(f,"dust",radial(a,29.986,ENTRY+.003),radial(a,67.881,ENTRY+.003),.029,.021)
    annulus(f,"pavers",58.364,61.301,ENTRY+.002,ENTRY+.012,216)
    for a in angles(180):
        x,y,z=radial(a,63.124,ENTRY)
        drum(f,"zinc",.158,z+.001,z+.071,12,(x,y,0))
        drum(f,"lens",.099,z+.065,z+.081,12,(x,y,0))
    for a in [.468,.971,1.533,2.167,2.621,3.11,3.647,4.168,4.695,5.22,5.818]:
        for sign in [-1,1]:
            path=[]
            for d in [0,5,10,16,21,26]:
                r=78.453-d*.398
                h=.23+(d+1)*(ENTRY-.23)/27
                x,y,_=radial(a,r,h,sign*.562)
                rod(f,"flashing",(x,y,h),(x,y,h+.954),.043,8)
                path.append((x,y,h+.954))
            tube(f,"rail",path,.054,10)
    # Sectors of the inclined green roof including the radial access paths.
    for i,(start,end) in enumerate([(.361,.872),(1.049,1.449),(1.549,1.946),(2.206,2.767),
                                    (2.921,3.525),(3.613,4.028),(4.345,4.777),(4.887,5.433),(5.561,5.927)]):
        for j,(r,R,z,t) in enumerate([(31.336,39.917,11.571,8.077),(40.561,46.897,7.612,6.344),
                                     (47.491,53.544,6.205,5.318)]):
            arc=(start,end)
            section(g,["drain","plinth-stone","landscape","plinth-stone"],
                   [(r,ENTRY),(R,ENTRY),(R,t),(r,z)],27,arc)
            for d,h in [(r,z),(R,t)]:ring(g,"drain",d,h,.117,31,7,arc=arc)
            stream=skin()
            for m in range(4):
                y=(m+.5)*.25
                rr=r+(R-r)*y
                h=z+(t-z)*y
                trim="foliage"+str([1,2,2,1][m] if j!=1 else [2,3,3,2][m])
                a,b=rr-(R-r)*.124,rr+(R-r)*.124
                K=(z-t)*.124
                section(g,[trim],[(a,h+K-.087),(b,h-K-.082),(b,h-K+.267),
                                  (rr,h+.316),(a,h+K+.259)],28,arc)
                count=round(rr*(end-start)/.711)
                for n in range(count):
                    phi=start+(end-start)*(n+.5)/count
                    p=radial(phi,rr+sample(seed,-.491,.491),h+.277)
                    crown(stream,p,(.537,.562,sample(seed,.134,.342)),1+j,seed)
            finish(stream,"shrub-bed",group)
        annulus(g,"plinth-stone",53.721,54.294,ENTRY,5.113,36,(start,end))
        for sign in [start,end]:
            beam(g,"granite",radial(sign,31.282,11.672),radial(sign,39.918,8.079),.171,.284)
            beam(g,"granite",radial(sign,39.918,8.079),radial(sign,53.92,5.277),.171,.284)
    finish(s,"entry-stair-and-podium",group,diameter=158.4)
    finish(f,"stone-court-joints-and-handrails",group)
    finish(g,"inclined-green-roof",group)

def facade(group):
    s=skin()
    w=skin()
    f=skin()
    # Central drum, compound radiused eave and dark ribbon of windows.
    drum(s,"throat",26.039,ENTRY,12.227,144)
    turn(s,"cap",[(26.721,4.362),(29.616,4.562),(30.024,6.452),(29.89,9.71),
                  (29.346,10.673),(28.828,11.322),(28.223,11.711),(27.189,11.971),
                  (25.732,12.261),(17.651,12.728),(14.912,12.823),(14.571,12.476)],240)
    annulus(s,"weather",13.118,27.167,12.116,12.278,144)
    annulus(s,"shell",14.432,15.637,12.317,12.972,144)
    ring(s,"rail",14.682,13.121,.106,144,10)
    deck=skin()
    for a in angles(108):
        for r,h,t in [(14.81,12.709,25.744),(25.751,12.214,28.189)]:
            beam(deck,"shell-line",radial(a,r,h+.104),radial(a,t,h-.367),.029,.036)
        p=radial(a,30.116,6.277)
        q=radial(a+tau/108,30.116,6.277)
        solid(w,"window",[p,q,p3(q,9.051),p3(p,9.051)])
        plate(w,"anodized",a,30.177,7.72,.049,2.943,.059)
        plate(w,"dust",a,30.206,6.058,1.793,.408,.153)
        if abs(sin(a))>.302 and (a<pi*.91 or a>pi*1.09) and (round(a*54/pi)%8==0):
            plate(s,"cap",a,30.157,7.581,.631,5.732,.864,.292)
    for i,a in enumerate(angles(36)):
        if i%12 in [11,0,1]:continue
        x,y,z=radial(a,20.892,12.55)
        box(deck,"flashing",(x,y,z),(2.861,6.433,.344),a,.093,.05)
        for j in range(3):
            box(deck,"vision",radial(a,20.94,12.767,(j-1)*.86),(.797,5.955,.142),a,.043,.052)
    for z,r in [(12.326,25.441),(12.754,17.027)]:ring(deck,"shell-line",r,z,.046,162,6)
    for m in range(-9,10):
        a=m*.0354
        u,v=radial(a-.01768,30.221,ENTRY+.034),radial(a+.01768,30.221,ENTRY+.034)
        solid(w,"window",[u,v,p3(v,10.176),p3(u,10.176)])
        plate(f,"rail",a,30.293,7.358,.099,5.724,.13,dx=.51)
        for h in [ENTRY+.147,ENTRY+2.816,ENTRY+3.927]:
            plate(f,"alloy",a,30.304,h,1.07,.099,.128)
        if m%2:
            for dy in [-1,1]:
                p=radial(a,30.343,ENTRY+.82,dy*.436)
                rod(f,"rail",p,p3(p,ENTRY+1.641),.031,10)
            plate(f,"lens",a,30.432,ENTRY+3.251,.727,.112,.148)
    for a in THREE:
        for k in [-1,1]:
            plate(f,"tiling",a+.396*k,29.912,7.556,.937,6.29,1.098,.287)
    finish(s,"sixty-metre-central-hall",group,diameter=60)
    finish(deck,"radial-rooflights",group)
    finish(w,"drum-glazing",group)
    finish(f,"door-leaves-and-hardware",group)

def atrium(group):
    s=skin()
    beams=skin()
    pipes=skin()
    supports=skin()
    def position(u,v,dz=0):
        r=28.857+29.727*v
        a=u*(.431-.069*v)
        z=12.403+1.911*sin(v*pi)+1.293*v+.519*(1-u*u)
        return Vector(radial(a,r,z+dz))
    for i in range(28):
        u=i/14-1
        x=(i+1)/14-1
        for j in range(18):
            t=j/18
            y=(j+1)/18
            p,q,w,r=position(u,t),position(u,y),position(x,y),position(x,t)
            checker(s,"canopy-pane",[p,q,w,r])
            beam(beams,"flashing",p,q,.089,.15)
            beam(beams,"rail",q,w,.074,.091)
            if i==27:beam(beams,"flashing",w,r,.133,.197)
            if i%4==0 or i==27:
                a=u if i%4==0 else x
                l,m=position(a,t,-1.261),position(a,y,-1.261)
                rod(pipes,"anodised",l,m,.087,10)
                rod(pipes,"rail",l,position(a,t),.046,8)
                rod(pipes,"rail",l,position(a,y),.049,8)
            if j%5==2 or j==17:
                l,m=position(u,y,-1.261),position(x,y,-1.261)
                rod(pipes,"rail",q,l,.059,9)
                rod(pipes,"anodised",l,m,.096,10)
                rod(pipes,"rail",l,w,.052,8)
                if i%3==0:
                    box(pipes,"lens",l-(Vector((0,0,.134))),(.43,.719,.104),u*.361,.034)
    for i in [-12,-7,7,12]:
        for v in [.282,.896]:
            p=position(i/14,v)
            foot=p3(p,ENTRY)
            drum(supports,"zinc",.434,ENTRY,ENTRY+.537,24,p3(p,0),.062)
            rod(supports,"alloy",foot,p-Vector((0,0,1.249)),.25,24)
            for d in [-.122,.12]:
                rod(supports,"rail",p-Vector((0,0,2.954)),position(i/14+d,v),.108,10)
            ring(supports,"steel",.257,ENTRY+2.5,.022,18,6,p3(p,0))
    for a in angles(12):
        x,y,z=radial(a,5.113,ENTRY)
        y-=50.362
        drum(supports,"granite",.177,z,z+.902,14,(x,y,0),.022)
        drum(supports,"flashing",.181,z+.681,z+.762,16,(x,y,0))
    for side in [-1,1]:
        for k in range(6):
            x=side*(5.873+.927*k)
            box(supports,"zinc",(x,-38.617,ENTRY+.471),(.367,1.427,.942),bevel=.081)
            box(supports,"rail",(x,-38.617,ENTRY+.938),(.371,1.201,.12),bevel=.042)
            box(supports,"lens",(x,-39.238,ENTRY+.858),(.199,.121,.049))
        for y in [-35.776,-41.213,-44.117]:
            for k in range(5):
                x=side*(5.93+1.411*k)
                drum(supports,"alloy",.049,ENTRY,ENTRY+.872,10,(x,y,0))
                drum(supports,"throat",.176,ENTRY,ENTRY+.051,14,(x,y,0),.021)
                if k<4:
                    box(supports,"red",(x+.706*side,y,ENTRY+.792),(1.407,.031,.071))
    finish(s,"fan-shaped-glass-awning",group)
    finish(beams,"awning-grid",group)
    finish(pipes,"canopy-tension-truss",group)
    finish(supports,"ticket-gates-and-piers",group)


def walkway(group):
    roof=skin()
    glass=skin()
    frame=skin()
    # A glazed skywalk cantilevers out to the grounds. A second canopy
    # wraps the eastern stair. Stop at the perimeter of the tower site.
    points=curve([(.958,28.303,11.422),(.943,34.241,10.923),
                  (.953,45.824,8.735),(.953,52.643,8.151),(1.081,60.935,8.176),
                  (1.142,66.562,7.543),(1.143,77.94,.841)],8)
    rows=[]
    for i,(a,r,h) in enumerate(points):
        line=[radial(a,r,h+k,d) for k,d in [(-.556,-2.67),(-.556,2.67),(.004,2.67),(.004,-2.67)]]
        rows.append(line)
        if i%6==0 and i<44:
            for d in [-1.656,1.656]:
                v=radial(a,r,h-.269,d)
                low=ENTRY if r<=68 else .228+(78.62-r)*.401
                if h>low+.278:rod(frame,"tiling",p3(v,low-.051),v,.283,12)
        for k in [-1,1]:
            p=radial(a,r,h,2.589*k)
            if i%2==0:
                rod(frame,"rail",p,p3(p,h+2.873),.072,10)
                beam(frame,"alloy",p3(p,h+2.878),radial(a,r,h+3.388),.132,.101)
            if i==0:continue
            b,u,t=points[i-1]
            q=radial(b,u,t,2.589*k)
            for z in [.113,1.244,2.842]:
                rod(frame,"anodized",p3(p,h+z),p3(q,t+z),.058,8)
            checker(glass,"deck-glass",[q,p,p3(p,h+1.242),p3(q,t+1.242)])
            checker(glass,"canopy-pane",[p3(p,h+2.878),p3(q,t+2.878),
                                         radial(b,u,t+3.393),radial(a,r,h+3.393)])
        if i and i>38:
            b,u,t=points[i-1]
            beam(frame,"dust",radial(a,r,h+.059,-2.63),radial(a,r,h+.059,2.63),.207,.133)
    loft(roof,"cladding",rows,smooth=False,caps=True)
    for j in range(24):
        a=1.216+j*.623/24
        b=a+.623/24
        for k in range(8):
            r=52.721+k*2.962
            h=11.48+.851*sin(k*pi/8)
            u=r+2.962
            t=11.48+.851*sin((k+1)*pi/8)
            p,q,v,w=radial(a,r,h),radial(b,r,h),radial(b,u,t),radial(a,u,t)
            checker(glass,"canopy-pane" if k<4 else "cap",[p,w,v,q])
            beam(frame,"flashing",p,q,.091,.174)
            beam(frame,"alloy",p,w,.121,.18)
            if k==7:beam(frame,"cladding",w,v,.179,.348)
            if j%6==0:
                rod(frame,"rail",p,p3(w,t-1),.054,8)
                rod(frame,"rail",p3(p,h-1),p3(w,t-1),.089,8)
                if k in (1,6):
                    rod(frame,"tiling",p3(p,ENTRY if r<68 else 1.333),p,.276,14)
    finish(glass,"eastern-stair-and-skywalk-glass",group)
    finish(roof,"folded-approach-walk",group)
    finish(frame,"stair-steel-and-roof-truss",group)

def plaza(parent):
    group=node("landscaped-podium",parent)
    paving(group)
    facade(group)
    atrium(group)
    walkway(group)

def build(root):
    palette()
    root["height"]=468
    root["steelSphereHeights"]=[LOW,HIGH,342.]
    root["globeCount"]=11
    spheres(root)
    main_shafts(root)
    communications(root)
    plaza(root)
