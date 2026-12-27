"""Tour Eiffel | 2025, after TDF's DAB+ and the first-floor renovation.
Metres. Champ-de-Mars faces -Y, Trocadéro +Y. The ground datum on plate I
is +33.50, NOT the +36.00 axis of the iron bearings. The plates sometimes
show a sloping face flattened (rabattement), not an orthographic elevation.
"""
UP=Vector((0,0,1))
X=Vector((1,0,0))
F=Vector((0,-1,0))
Q=pi*.5
SLOPE=(82.487-38.25)/88
FIRST,SECOND,THIRD=57.63,115.73,276.13
# Plate I. (joint altitude, external chord-centre square, central opening).
# Keep the breaks in slope rather than easing the entire profile as a spline.
FRAME=[
    (2.5,116.4,86.4),
    (6.5,112.487,82.487),(17.5,101.427,71.427),
    (28.5,90.368,60.368),(39.5,79.309,49.309),(50.5,68.25,38.25),
    (57.5,62.70,32.70),(68.5,55.30,27.10),(79.5,48.95,22.65),
    (90.5,43.2,18.8),(100.7,38.32,15.68),(110.7,33.8268,12.7116),
    (115.5,31.704,10.88),(126.8,28.6715,8.8871),
    (137.5,25.80,7.),(148.1,23.60,4.536),(158.6,21.60,3.294),
    (169.1,20.01,1.86),(179.1,18.50,.50),(189.1,17.40,0),
    (198.70,16.46,0),(207.79,15.58,0),(216.39,14.74,0),
    (224.52,13.94,0),(232.21,13.19,0),(239.5,12.48,0),
    (246.38,11.81,0),(252.9,11.17,0),(259.07,10.57,0),
    (264.90,10.,0),(276.13,10.,0)]
def trace(z):
    for (a,u,x),(b,v,y) in zip(FRAME,FRAME[1:]):
        if z<=b:
            f=(z-a)/(b-a)
            return (u+(v-u)*f)/2,(x+(y-x)*f)/2
    return 5.,0.
def pt(x,y,z=0):return Vector((x,y,z))
def xr(x,r,z=0):return pt(x,-r,z)
def rot(p,a):return Vector(radial(a,-p.y,p.z,p.x))
def lerp(a,b,t):return a+(b-a)*t
def seq(a,b,n):return [a+(b-a)*(i+.5)/n for i in range(n)]
def stroke(s,k,points,w,h=None,normal=UP):
    for a,b in zip(points,points[1:]):beam(s,k,a,b,w,h,normal)
def slab(s,k,x,r,z,w,d,h,b=0):box(s,k,xr(x,r,z),(w,d,h),bevel=b)
def wheel(s,name,parent,n=4,start=0):
    src=finish(s,name,parent,az=start)
    for i in range(1,n):repeat(src,parent,az=start+i*tau/n)
    return src
def palette():
    # Three tones of Brun Tour Eiffel, with warmer cut edges and splice plates.
    finishes.update({
        "brun0":("826b58",.38,.47),"brun1":("907966",.38,.44),
        "brun2":("a18b75",.4,.43),"angles":("a98d70",.39,.43),
        "brackets":("745c48",.38,.49),"ombre":("493c33",.38,.56),
        "hot-rivet":("b89c7f",.53,.39),"gilding":("ffcf69",.59,.3),
        "pars":("756251",.21,.59),"bleu":("4e6570",.62,.18),
        "rouge":("8e2630",.55,.36),"wine":("521729",.43,.36),
        "cable":("34302c",.55,.54),"block":("b4a592",.04,.75),
        "dressed":("cebfab",.04,.66),"walk":("9c8976",.13,.61)})
def head(s,p,n,u,r=.023,k="hot-rivet"):
    # Six-sided stud with a rounded shoulder, normal to its plate.
    v=n.cross(u)
    d=[u*cos(tau*i/6)+v*sin(tau*i/6) for i in range(6)]
    loft(s,k,[[p+e*r for e in d],
              [p+n*(.61*r)+e*(.78*r) for e in d],[p+n*(.95*r)]],smooth=True)
def studrow(s,p,q,n,count,r=.024,k="hot-rivet"):
    u=n.cross(q-p).normalized().cross(n)
    for t in seq(0,1,count):head(s,lerp(p,q,t),n,u,r,k)
def trellis(s,p,q,out,w=.8,d=.724,k="brun0",pitch=1.,twin=True,studs=False):
    # Hollow built-up section. Paired lacing on the faces, alternating lacing
    # in the returns. Rolled corners receive separate little return flanges.
    axis=(q-p).normalized()
    u=out.cross(axis).normalized()
    n=axis.cross(u)
    r=.039 if w>=.5 else .027
    a=u*(w/2-r*.7)
    b=n*(d/2-r*.7)
    for i in (-1,1):
        for j in (-1,1):
            off=i*a+j*b
            beam(s,k,p+off,q+off,2*r,.035,n)
            off=off+i*u*(r-.018)-j*n*r
            beam(s,k,p+off,q+off,.035,r*2.45,n)
    count=max(3,round((q-p).length/(w*pitch)))
    for h in range(count):
        l=lerp(p,q,h/count)
        rgt=lerp(p,q,(h+1)/count)
        t=(-1)**h
        for j in (-1,1):
            beam(s,k,l+j*b+t*a,rgt+j*b-t*a,.052,.033,n)
            if twin:
                m=j*(b-n*.035)
                beam(s,k,l+m-t*a,rgt+m+t*a,.047,.035,n)
            beam(s,k,l+j*a+t*b,rgt+j*a-t*b,.045,.032,u)
    if studs:
        for j in (-1,1):
            f=j*a+b+n*.016
            studrow(s,p+f,q+f,n,count*2,.021)
def dense_x(s,k,p,q,b,t,count,w,d,normal,pickets=0):
    # Crossed diagonals continue across the next bay at the belt trusses.
    for i in range(-1,count):
        for a,h in ((p,b),(q,t)):
            ea=q if a==p else p
            eh=t if h==b else b
            left=lerp(a,ea,i/count)
            right=lerp(h,eh,(i+2)/count)
            start=left if i>=0 else lerp(left,right,.5)
            end=right if i+2<=count else lerp(left,right,.5)
            off=normal*(d/2 if a==p else -d/2)
            beam(s,k,start+off,end+off,w,d,normal)
    if pickets:
        for f in circle(0,1,pickets):
            beam(s,k,lerp(p,q,f),lerp(b,t,f),w*1.12,d*2.36,normal)
    for a,c in ((p,q),(b,t)):beam(s,k,a,c,w*1.66,d*2.81,normal)
def gpanel(s,k,p,q,a,b,n,d):
    sign=1 if (q-p).cross(a-p).dot(n)>=0 else -1
    loft(s,k,[[u,v,v-n*d,u-n*d][::sign] for u,v in ((p,q),(a,b))],smooth=False,caps=True)
# Original line alphabet on a 6 x 9 grid, swept with gilded metal. Keep
# the actual capitals independent of the fonts installed on the host.
LETTER={
    "A":"00294960 1454","B":"0009495867554505 45546362514000",
    "C":"68591908070211205061","D":"000939586762413000",
    "E":"69090060 0555","F":"690900 0555","G":"685919080702112050616434",
    "H":"0009 6960 0565","I":"0900","J":"196962512001",
    "K":"0900 0369 2560","L":"090060","M":"0009346960",
    "N":"00096069","O":"19596867626150100102070819",
    "P":"0009495867554404","Q":"19596867626150100102070819 3260",
    "R":"0009495867554404 3460","S":"685919080715546362511001",
    "T":"0969 3930","U":"09021120506169","V":"093069","W":"0910345069",
    "X":"0069 0960","Y":"093469 3430","Z":"09690060","-":"0454","_":""}

def legend(s,k,word,x,r,z,f,d=.018):
    start=x-(len(word)*8.6-2.6)*f*.5
    for j,c in enumerate(word):
        for g in LETTER[c].split():
            stroke(s,k,[xr(start+(int(u)+j*8.6+(3 if c=="I" else 0))*f,r,z+int(v)*f)
                       for u,v in zip(g[::2],g[1::2])],f*1.19,d,F)

# Assembly: ossature
def chord(s,p,q,w,k):
    # The large lower sections are measured in a horizontal cut, not normal
    # to the column. Splice bands, angle cheeks and cover strips stay plumb.
    for t in (0,.333,.667,1.):
        at=lerp(p,q,t)
        slab(s,"brackets",at.x,-at.y,at.z,w+.047,w+.047,.255)
    loft(s,k,[[v+pt(dx,dy)*w*.5 for dx,dy in ((1,1),(-1,1),(-1,-1),(1,-1))]
               for v in (p,q)],smooth=False,caps=True)
    for i in range(4):
        n=rot(F,Q*i)
        u=rot(X,Q*i)
        for j in (-1,0,1):
            t=n*(w/2+.013)+j*u*(w*.5-.051)
            beam(s,"brackets" if j==0 else k,p+t,q+t,w*(.21 if j==0 else .115),.039,n)
            if j and (w>.7 or i<2):
                t+=n*.023
                studrow(s,p+t,q+t,n,max(4,round((q-p).length/.168)),.022 if w>.7 else .018)
def gusset(s,p,n,w,k):
    u=UP.cross(n).normalized()
    v=n.cross(u)
    r=p+n*.024
    beam(s,k,r-.68*w*u,r+.68*w*u,1.49*w,.057,n)
    for j in (-1,1):
        c=r+n*.027+j*u*.535*w
        studrow(s,c-.52*w*v,c+.52*w*v,n,6,.023)
def st_andrew(s,p,q,b,t,out,lower,crossbar,z):
    # p--q bottom, b--t top. The bolted joint is at the intersection of
    # the two diagonals, off mid-height when a bay tapers.
    k="brun0" if z<58 else ("brun1" if z<163 else "brun2")
    m=(q-p).length/((q-p).length+(t-b).length)
    centre=lerp(p,t,m)
    n=(q-p).cross(t-p).normalized()
    if n.dot(out)<0:n=-n
    w=.8 if lower else .50
    d=.729 if lower else .486
    for a,c in ((p,t),(q,b)):
        trellis(s,a,c,n,w,d,k,1.12,True,z<90)
        for f in (.075,.925):
            h=lerp(a,c,f)+n*(d*.5)
            g=(c-a).normalized()*w*.49
            beam(s,k,h-g,h+g,w+.085,.076,n)
    if crossbar:
        trellis(s,lerp(p,b,m),lerp(q,t,m),n,w,d,k,1.1)
        trellis(s,(p+q)*.5,(b+t)*.5,n,w,d,k,1.1)
    for j in (-1,1):gusset(s,centre+n*(j*d/2),n*j,w,"brackets" if lower else k)
    for v in (p,q):gusset(s,v+n*(d*.54),n,w*1.3,k)
def ossature(root):
    palette()
    # A lower corner and an upper face. Four linked rotations make the
    # sixteen sloping walls below the second deck and only four above it.
    sector=node("riveted-quarter",root)
    for row in range(30):
        z,o,g=FRAME[row]
        top,h,l=FRAME[row+1]
        a,b,c,d=o/2,g/2,h/2,l/2
        s=skin()
        k="brun0" if row<=5 else ("brun1" if row<=15 else "brun2")
        if row<=11:
            p=[xr(b,a,z),xr(a,a,z),xr(a,b,z),xr(b,b,z)]
            q=[xr(d,c,top),xr(c,c,top),xr(c,d,top),xr(d,d,top)]
            for i in range(4):
                chord(s,p[i],q[i],.877 if row<=5 else .834,k)
                j=(i+1)%4
                u,v,r,t=p[i],p[j],q[i],q[j]
                n=rot(F,Q*i)
                if row==0:
                    low=2.04 if i<2 else 1.31
                    dense_x(s,k,lerp(r,u,low/4),lerp(t,v,low/4),r,t,7,.131,.132,n,3)
                elif row==5 or row==11:
                    dense_x(s,k,u,v,r,t,4 if row==5 else 5,.235,.12,n,4)
                elif row==10:
                    x,y=lerp(u,r,.375),lerp(v,t,.375)
                    dense_x(s,k,u,v,x,y,7,.18,.093,n,2)
                    for f in (0,.5):
                        st_andrew(s,lerp(x,y,f),lerp(x,y,f+.5),lerp(r,t,f),lerp(r,t,f+.5),n,False,False,z)
                    trellis(s,(x+y)*.5,(r+t)*.5,n,.59,.564,k)
                else:
                    st_andrew(s,u,v,r,t,n,True,True,z)
                    if row==4 and i<2:
                        m=n*.504
                        x,y=lerp(u,r,4/11)+m,lerp(v,t,4/11)+m
                        dense_x(s,k,u+m,v+m,x,y,8,.189,.12,n,2)
                        dense_x(s,k,x,y,r+m,t+m,4,.27,.105,n,4)
                if row in (1,2,3,4,6,7,8,9,10):
                    trellis(s,r,t,n,.80,.734,k,1.14,True,i<2)
            if 0<row<11:
                trellis(s,q[0],q[2],UP,.79,.671,k,1.15,False)
            if row in (1,2,3,6,7,8,9):
                for i in (0,1):
                    out=rot(F,Q*i)
                    for u in (.11,.32,.68,.89):
                        spot=lerp(q[i],q[i+1],u)+.491*UP-.451*out
                        beam(s,"brackets",spot-.24*UP+.22*out,spot,.078)
                        rod(s,"brackets",spot-.177*UP,spot+.121*UP,.164,14)
                        rod(s,"led",spot+.117*UP,spot+.137*UP,.148,14)
        else:
            chord(s,xr(a,a,z),xr(c,c,top),.526,k)
            for j in (-1,1):
                if b>0 or j==1:chord(s,xr(b*j,a,z),xr(d*j,c,top),.5,k)
                u,v=xr(b*j,a,z),xr(a*j,a,z)
                r,t=xr(d*j,c,top),xr(c*j,c,top)
                if row<29:
                    st_andrew(s,u,v,r,t,F,False,False,z)
                    trellis(s,r,t,F,.60,.52,k)
                else:
                    lo=z+2.9
                    dense_x(s,k,u,v,xr(0,5,lo),xr(j*5,5,lo),4,.131,.111,F,2)
                    for x in (0,2.5):
                        for la,lb in zip(circle(lo,top,3),circle(lo,top,3)[1:]):
                            p,q=xr(j*x,5,la),xr(j*(x+2.5),5,la)
                            beam(s,k,p,q,.17)
                            beam(s,k,p,q+UP*(lb-la),.135)
                            beam(s,k,q,p+UP*(lb-la),.135)
                        beam(s,k,xr(j*(x+2.5),5,lo),xr(j*(x+2.5),5,top),.285,.595,F)
            if row<=16:
                st_andrew(s,xr(-b,a,z),xr(b,a,z),xr(-d,c,top),xr(d,c,top),F,False,False,z)
                if d>.9:trellis(s,xr(-d,c,top),xr(d,c,top),F,.60,.52,k)
            # The historic intermediate platform and the guide columns need
            # room through the centre of the horizontal wind bracing.
            if row<29:
                trellis(s,xr(c,c,top),xr(2.33,2.33,top),UP,.437,.395,k,1.52,False)
                trellis(s,xr(c,0,top),xr(0,c,top),UP,.462,.477,k,1.55,False)
                beam(s,k,xr(-2.33,2.33,top),xr(2.33,2.33,top),.36,.38)
        finish(s,"treillis" if row else "sommier",sector,panel=row,joint=z)
    for i in range(1,4):
        inst=node("riveted-quarter",root,az=Q*i)
        for child in sector.children:
            copy=repeat(child,inst)
            copy["panel"]=child["panel"]
            copy["joint"]=child["joint"]

# Assembly: arches
SCALE=sqrt(1+SLOPE*SLOPE)
INNER=36.4064
OUTER=INNER+3.92
CZ=43.5-OUTER/SCALE
PITCH=2.5188/INNER
def arcpt(a,r,inner,d=0):
    z=CZ+r*cos(a)/SCALE
    return xr(r*sin(a),34.125+(50.5-z)*SLOPE-15*inner,z)+(F+UP*SLOPE)*(d/SCALE)
def swept(s,inner,lo,hi,r,w,h,k,d=0):
    steps=max(6,ceil((hi-lo)*100))
    rows=[]
    for t in circle(lo,hi,steps):
        rows.append([arcpt(t,r+i*w/2,inner,d+j*h/2)
                     for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))])
    loft(s,k,rows,smooth=False,caps=True)
def openwork(s,inner,i,n):
    offset=len(s["v"])
    mid=(i+.5)*PITCH
    rim=INNER+.6
    radial_dir=(arcpt(mid,rim+1,inner)-arcpt(mid,rim,inner)).normalized()
    across=n.cross(radial_dir).normalized()
    if across.x<0:across=-across
    base=arcpt(mid,rim,inner)+n*.226
    # Plate XI, figs. 14–16. A central stem and split fan, little wrought
    # scrolls curl in opposite directions above and below the ogee.
    for sign in (-1,1):
        t=sign*across
        beam(s,"brun0",base+.08*t,base+t*1.175+2.724*radial_dir,.105,.085,n)
        for top in (0,1):
            u=base+(.56 if top else .789)*t+(2.406 if top else .455)*radial_dir+n*.023
            points=[]
            for a in circle(0,1,32):
                theta=(-.263 if top else -2.46)+(6.78*a)
                r=(.468 if top else .434)*(1-.926*a)
                points.append(u+t*(r*cos(theta))+radial_dir*((1 if top else -1)*r*sin(theta)))
            if not top:beam(s,"angles",base+t*.358+radial_dir*.702,points[0],.061,.078,n)
            stroke(s,"angles",points,.069,.088,n)
            head(s,points[-1]+.042*n,n,t,.068,"brun0")
    beam(s,"brun0",base-.082*radial_dir,base+2.79*radial_dir,.105,.169,n)
    d=base+1.122*radial_dir+n*.045
    stroke(s,"brun0",[d+1.034*(cos(t)*across+sin(t)*radial_dir) for t in circle(0,pi,28)],.126,.112,n)
    for sign in (-1,1):
        p=d+sign*across*1.035
        beam(s,"brun0",p,p-radial_dir*1.16,.129,.11,n)
        head(s,p+n*.055,n,across,.046)
    studrow(s,base+.09*n,base+2.72*radial_dir+.09*n,n,11)
    # Last three fields taper to the inclined chord.
    if abs(mid)>.71:
        r0=arcpt(0,0,inner)
        vertical=(UP-F*SLOPE)/SCALE
        for it in range(offset,len(s["v"])):
            v=Vector(s["v"][it])-r0
            a=atan2(v.x,v.dot(vertical))
            cut=cap_r(a)-.225
            if cut<rim+2.72:
                dist=hypot(v.x,v.dot(vertical))
                shift=(dist-rim)*((cut-rim)/2.72-1)
                s["v"][it]=r0+v+(X*sin(a)+vertical*cos(a))*shift
def cap_r(theta):
    # Clip the radial spandrel simultaneously at the springer and the
    # slanted leg. The top and bottom edges have very different curvatures.
    v=cos(theta)/SCALE
    return min((43.38-CZ)/v,(19.125+(50.5-CZ)*SLOPE)/(abs(sin(theta))+v*SLOPE))
def tympan(s,inner,i,n):
    a,b=i*PITCH,(i+1)*PITCH
    t=a
    r=cap_r(t)
    if r>OUTER:
        p=arcpt(t,OUTER,inner)
        q=arcpt(t,r,inner)
        beam(s,"brun0",p,q,.284,.518,n)
        studrow(s,p+.267*n,q+.267*n,n,ceil((r-OUTER)*5))
    rows=[]
    edge=[]
    for u in circle(-1,1,28):
        theta=a+(u+1)*PITCH/2
        end=cap_r(theta)
        if end<OUTER:continue
        y=max(OUTER-.033,end-.162-1.418*(1-sqrt(max(0,1-u*u))))
        p=arcpt(theta,y,inner)
        q=arcpt(theta,end,inner)
        # Advance from left to right. The iron is solid above each cut-out.
        rows.append([p-.227*n,q-.227*n,q+.227*n,p+.227*n][::1-2*inner])
        edge.append(p+n*.236)
    if len(rows)>1:
        loft(s,"brun0",rows,smooth=False,caps=True)
        stroke(s,"angles",edge,.074,.067,n)
def arches(root):
    palette()
    for inner in (0,1):
        s=skin()
        n=(F+UP*SLOPE)*((1-2*inner)/SCALE)
        for i in range(-14,14):
            openwork(s,inner,i,n)
            if -11<=i<11:tympan(s,inner,i,n)
        for i in range(-14,15):
            t=PITCH*i
            start=arcpt(t,INNER+.556,inner)
            end=arcpt(t,min(OUTER-.53,cap_r(t)-.2),inner)
            beam(s,"brun0",start,end,.305,.469,n)
            for side in (-1,1):
                u=n.cross((end-start).normalized())
                off=side*.185*u+.245*n
                beam(s,"brun0",start+off,end+off,.057,.102,n)
                studrow(s,start+off+n*.052,end+off+n*.052,n,12)
        for r,span in ((INNER+.3,1.681),(OUTER-.3,PITCH*11.13)):
            swept(s,inner,-span,span,r,.596,.492,"brun0")
            for e in (-1,1):
                swept(s,inner,-span,span,r+e*.269,.062,.751,"angles")
                for a in seq(-span,span,round(2*span*r/.172)):
                    head(s,arcpt(a,r+e*.188,inner)+.245*n,n,n.cross(UP).normalized(),.026)
            if r<37:
                # Last tapered webs tie the springers back to the feet.
                for j in (-1,1):
                    for m in range(3):
                        z=4.64+1.97*m
                        t=acos((z-CZ)*SCALE/r)*j
                        a=arcpt(t,r,inner)
                        o,c=trace(z+1.94)
                        b=xr(j*c,o if not inner else c,z+1.94)
                        beam(s,"brun0",a,b,.157,.218,n)
                        beam(s,"brun0",b,arcpt(acos((z+1.94-CZ)*SCALE/r)*j,r,inner),.173,.216,n)
        wheel(s,"courtyard-arch" if inner else "volute-arch",root)
    s=skin()
    for a in (-.475,0,.475):
        for r in (INNER+.33,OUTER-.295):
            p,q=arcpt(a,r,0),arcpt(a,r,1)
            trellis(s,p,q,UP,.469,.433,"brun0",1.38,False)
        for i in range(5):
            p,q=arcpt(a,INNER+.33,0),arcpt(a,OUTER-.295,0)
            shift=F*(-3*i)
            beam(s,"brun0",p+shift,q+shift,.24)
            beam(s,"brun0",p+shift,q+shift-3*F,.14)
            beam(s,"brun0",q+shift,p+shift-3*F,.14)
    wheel(s,"arch-diaphragm",root)

# Assembly: ceintures
def ceintures(root):
    palette()
    s=skin()
    for z,top,panels,w,k in (
            (43.5,50.5,11,.337,"brun0"),(50.5,57.5,9,.291,"brun0"),
            (100.7,104.45,8,.206,"brun1"),(110.7,115.5,6,.241,"brun1")):
        r,x=trace(z)
        h,y=trace(top)
        for depth,rad in ((r,h),(x,y)):
            n=(F*(top-z)+UP*(depth-rad)).normalized()
            p,q=xr(-x,depth,z),xr(x,depth,z)
            b,t=xr(-y,rad,top),xr(y,rad,top)
            dense_x(s,k,p,q,b,t,panels,w,w*.49,n,panels)
            # Double return lips, end gaskets and hot rivets.
            for left,right in ((p,q),(b,t)):
                for j in (-1,1):
                    up=n.cross(X)*j*w*.7
                    beam(s,k,left+up,right+up,.082,.835,n)
                    off=n*.321+up*.7
                    studrow(s,left+off,right+off,n,round((right-left).length/.23))
            for f in circle(0,1,panels)[1:-1]:
                p0,p1=lerp(p,q,f),lerp(b,t,f)
                for side in (-1,1):
                    off=X*w*side*.51+n*w*.61
                    beam(s,"brackets",p0+off,p1+off,.092,.127,n)
                    studrow(s,p0+off+n*.064,p1+off+n*.064,n,round((p1-p0).length/.21))
        for f in seq(-1,1,panels):
            u,v=xr(x*f,x,z),xr(x*f,r,z)
            a,b=xr(y*f,y,top),xr(y*f,h,top)
            beam(s,k,u,v,.308,.46)
            beam(s,k,a,b,.286,.56)
            for j in range(3):
                g=lerp(u,v,j/3)
                t=lerp(a,b,j/3)
                beam(s,k,g,t,.196)
                beam(s,k,g,lerp(a,b,(j+1)/3),.162)
                beam(s,k,t,lerp(u,v,(j+1)/3),.162)
    # Between the two close-spaced bands the four faces exchange loads
    # across four diagonal openings. No false floor at this level.
    z=104.45
    h,x=trace(z)
    for d,r in ((x,6.3558),(h,16.9134)):
        for j in (1,-1):
            p,q=xr(j*x,d,z),xr(0,d,z)
            a,b=xr(j*6.3558,r,110.7),xr(0,r,110.7)
            trellis(s,p,b,F,.51,.51,"brun1")
            trellis(s,q,a,F,.51,.51,"brun1")
        trellis(s,xr(0,d,z),xr(0,r,110.7),F,.5,.5,"brun1")
    wheel(s,"floor-trusses",root)

# Assembly: frieze
# View from the Champ-de-Mars, then La Bourdonnais, Trocadéro, Grenelle.
SCIENTISTS=(
    "CAUCHY BELGRAND REGNAULT FRESNEL DE_PRONY VICAT EBELMEN COULOMB POINSOT FOUCAULT DELAUNAY MORIN HAUY COMBES THENARD ARAGO POISSON MONGE",
    "PETIET DAGUERRE WURTZ LEVERRIER PERDONNET DELAMBRE MALUS BREGUET POLONCEAU DUMAS CLAPEYRON BORDA FOURIER BICHAT SAUVAGE PELOUZE CARNOT LAME",
    "SEGUIN LALANDE TRESCA PONCELET BRESSE LAGRANGE BELANGER CUVIER LAPLACE DULONG CHASLES LAVOISIER AMPERE CHEVREUL FLACHAT NAVIER LEGENDRE CHAPTAL",
    "JAMIN GAY-LUSSAC FIZEAU SCHNEIDER LECHATELIER BERTHIER BARRAL DE_DION GOUIN JOUSSELIN BROCA BECQUEREL CORIOLIS CAIL TRIGER GIFFARD PERRIER STURM")
def frieze(root):
    palette()
    for side,words in enumerate(SCIENTISTS):
        for i,word in enumerate(words.split()):
            s=skin()
            widths=[1 if c=="I" else 4 if c=="_" else 6 for c in word]
            full=sum(widths)+(len(word)-1)*2.75
            f=min(.051,3.025/full)
            left=(i-8.5)*3.867-full*f/2
            for c,w in zip(word,widths):
                for g in LETTER[c].split():
                    points=[xr(left+int(x)*f,34.849,51.932+int(z)*.061) for x,z in zip(g[::2],g[1::2])]
                    stroke(s,"gilding",points,.058,.059,F)
                    for p in points:rod(s,"gilding",p-.0289*F,p+.0289*F,.0288,8)
                left+=(w+2.75)*f
            finish(s,"golden-name",root,az=Q*side,honouree=word,face=side)

# Assembly: gallery
def cove_r(t):
    return 34.81-.164*sin(t*pi)+.86*t**3
def cove(z):
    return min(1,max(0,(z-52.7)/3.27))
def fascia(s):
    # Battered, curved soffit. 18 fields per face. A raised return at each
    # joint and a separate profiled cast scroll under the gallery floor.
    pitch=3.867
    for i in range(18):
        x=(i-9)*pitch
        for j in range(2):
            rows=[]
            for z in [50.36,51.72]+circle(52.7,55.97,12):
                d=cove_r(cove(z))
                a=x+pitch*j/2
                b=a+pitch/2
                rows.append([xr(a,d,z),xr(b,d,z),xr(b,d-.13,z),xr(a,d-.13,z)])
            loft(s,"brun0",rows,smooth=False,caps=True)
            stroke(s,"brackets",[row[0] for row in rows[2:]],.044,.044,X)
        if i:
            for j in (-1,1):
                pts=[xr(x+j*.143,cove_r(cove(z))+.155,z) for z in circle(52.88,56.12,14)]
                stroke(s,"brun0",pts,.38,.146,X)
                for p in pts:head(s,p+F*.192,F,X,.038)
                a=xr(x+j*.155,36.175,55.77)
                stroke(s,"angles",[a+(.346-.31*t)*(cos(2.62+t*8.51)*F+sin(2.62+t*8.51)*UP)
                                   for t in circle(0,1,48)],.129,.122,X)
                rod(s,"brackets",a-X*.07,a+X*.07,.099,14)
            slab(s,"brackets",x,35.99,55.86,.329,.861,.39,.083)
            for z,w,d,h in ((51.23,.38,.23,.28),(51.41,.523,.282,.124),(51.81,.338,.24,.756),
                              (52.32,.409,.345,.402),(52.529,.532,.517,.157),(52.731,.64,.6,.199),
                              (52.89,.751,.719,.138),(53.063,.431,.46,.28)):
                slab(s,"brun0",x,34.931,z,w,d,h,.031)
            slab(s,"brackets",x,35.105,53.91,.285,.16,1.877,.026)
        for t in (.13,.87):
            slab(s,"brackets",x+t*pitch,34.931,50.916,.139,.197,.25,.011)
            head(s,xr(x+t*pitch,35.037,50.92),F,X,.064)
        for z in (51.613,53.415,54.862):
            studrow(s,xr(x,cove_r(cove(z))+.009,z),xr(x+pitch,cove_r(cove(z))+.009,z),F,17,.024)
    for z,d,w,h in ((50.37,34.55,.79,.142),(50.73,34.72,.219,.16),(50.939,34.84,.157,.108),
                    (51.219,34.832,.094,.077),(51.725,34.86,.087,.042),
                    (52.729,34.835,.084,.095),(55.95,35.639,.27,.208)):
        slab(s,"brun0",0,d,z,2*d,w,h,.015)
    # Close the widening mitres at the four corners of the cove.
    for j in (-1,1):
        for a,b in zip(circle(0,1,14),circle(0,1,14)[1:]):
            path=[xr(j*x,cove_r(t),52.7+3.27*t) for t,x in
                  ((a,34.797),(a,max(34.8,cove_r(a))),(b,max(34.8,cove_r(b))),(b,34.797))]
            solid(s,"brun0",path[::j])
    for x in seq(-34.8,34.8,18):
        beam(s,"brackets",xr(x,34.1,50.58),xr(x,34.9,56.21),.263)
        beam(s,"brackets",xr(x,34.9,56.13),xr(.94*x,31.67,56.08),.315)
def grille(s,p,q,h,n,k,fine):
    # Balustrade including the secondary stainless mesh, mounted inside
    # the cover strips so each bay remains open to the sky behind it.
    for f in circle(0,1,n):
        v=lerp(p,q,f)
        beam(s,k,v,v+h*UP,.062)
    for z in (0,.17,1.036,h):beam(s,k,p+z*UP,q+z*UP,.073)
    for f in seq(0,1,n*fine):
        v=lerp(p,q,f)
        beam(s,"cable",v,v+h*UP,.013)
    for z in seq(.05,h,11):beam(s,"cable",p+z*UP,q+z*UP,.013)
def gallery(root):
    palette()
    s=skin()
    fascia(s)
    wheel(s,"cast-consoles",root)
    s=skin()
    # Public lower gallery originally offset below the main floor.
    for k,ri,ro,z,h in (("brackets",32.,35.845,56.27,.237),
                          ("walk",32.15,35.71,56.425,.074),
                          ("brun0",32.,35.845,63.093,.157)):
        prism(s,k,[(-ro,-ro),(ro,-ro),(ri,-ri),(-ri,-ri)],z-h/2,z+h/2)
    for d,z,h,w in ((35.751,56.151,.463,.22),(35.87,56.401,.152,.158),
                    (35.81,62.894,.276,.235),(35.93,63.112,.149,.17),
                    (32.332,62.895,.264,.257)):
        slab(s,"brun0",0,d,z,2*d,w,h,.022)
    for i in range(18):
        p=xr((i-9)*3.92,35.342,56.44)
        q=p+X*3.92
        grille(s,p,q,1.47,4,"brun0",7)
        for v in (p,(p+q)*.5):
            beam(s,"brackets",v+UP*1.47,v+UP*6.638,.049)
        for f in seq(0,1,24):
            u=lerp(p,q,f)
            beam(s,"cable",u+UP*1.47,u+UP*6.548,.015)
        for z in seq(1.49,6.5,23):
            beam(s,"cable",p+UP*z,q+UP*z,.014)
        for z in (1.51,3.16,4.79):
            beam(s,"brun0",p+UP*z,q+UP*z,.031)
        for j in range(3):
            u=lerp(p,q,(j+.5)/3)
            rod(s,"brun0",u-.231*UP,u+.141*F-.26*UP,.039)
            oval(s,"led",u+.158*F-.267*UP,(.049,.052,.045),9,5)
        beam(s,"brun0",p,p+UP*6.584,.193,.284,F)
        beam(s,"brun0",p+UP*6.368,p+UP*6.368-F*3.216,.206)
        for z,r in ((56.774,.188),(57.648,.135),(62.415,.174),(62.668,.203)):
            slab(s,"brun0",p.x,-p.y,z,r*2,r*2,.122,.023)
        # Segmented shade and the concealed channel return of the roof.
        for f in seq(0,1,6):
            t=lerp(p,q,f)+6.519*UP
            beam(s,"brackets",t,t-3.23*F,.032,.081)
    for j in (-1,1):
        for h in range(3):
            p=xr(32.29*j,32.176,56.39)
            beam(s,"brun0",p+h*j*X*1.153,p+h*j*X*1.153+6.559*UP,.142)
    wheel(s,"perimeter-gallery",root)
    # Enlarge the early 37.9 m gallery to the apparent present-day width
    # in two rectified facades, keeping the existing column spacing. A
    # smaller open deck is visible above the lower restaurant.
    s=skin()
    ri,ro=13.35,15.35
    prism(s,"brun1",[(-ro,-ro),(ro,-ro),(ri,-ri),(-ri,-ri)],120.209,120.481)
    for z,r,w,h in ((110.56,16.88,.43,.451),(111.,16.97,.492,.2),
                    (115.338,20.21,.566,.612),(115.70,20.401,.169,.245),
                    (120.436,15.352,.218,.337)):
        slab(s,"brun1",0,r,z,r*2,w,h,.026)
    for i in range(12):
        x=i-6
        p=xr(x*2.798,17.,110.802)
        path=[xr(x*(2.798+.584*t*t),16.984+3.269*t*t,110.81+t*4.398) for t in circle(0,1,12)]
        stroke(s,"brun1",path,.212,.238,X)
        for a,b in zip(circle(0,1,12),circle(0,1,12)[1:]):
            p0,q0=[xr(i*(2.798+.584*a*a),16.981+3.269*a*a,110.81+a*4.398) for i in (x,x+1)]
            p1,q1=[xr(i*(2.798+.584*b*b),16.981+3.269*b*b,110.81+b*4.398) for i in (x,x+1)]
            loft(s,"brun1",[[p,y,y-F*.069,p-F*.069] for p,y in ((p0,q0),(p1,q1))],smooth=False,caps=True)
        beam(s,"brun1",p+UP*.16,xr(x*3.368,20.097,115.594),.254)
        beam(s,"brun1",p+UP*4.57,p+UP*.6,.148)
        end=xr(x*2.708,15.18,115.30) if abs(x)>=4 else xr(x*2.1,12.88,115.30)
        beam(s,"brackets",p+UP*4.56,end,.276)
    grille(s,xr(-20.295,20.295,SECOND),xr(20.295,20.295,SECOND),2.17,24,"brun1",15)
    grille(s,xr(-15.19,15.19,120.5),xr(15.19,15.19,120.5),1.45,22,"brun1",12)
    # Faceted restaurant and viewing enclosure.
    for x in seq(-10.59,10.59,14):
        slab(s,"bleu",x,13.612,118.07,1.513,.12,4.58)
        slab(s,"brackets",x-.754,13.722,118.08,.125,.214,4.579)
        for z in (116.07,119.73):slab(s,"angles",x,13.712,z,1.52,.12,.12)
    for i in range(5):
        slab(s,"brun1",0,14.5,119.878+i*.107,29,.13,.063)
    wheel(s,"jules-verne",root)
    for i in range(4):
        s=skin()
        # A quadrant in diagonal coordinates. Cut through the actual
        # floor instead of placing sealed plates across the lift paths.
        for sign in (-1,1):
            edge=20.49*sqrt(2)
            coords=[(0,10.36),(0,2.64*sqrt(2)),(1.32*sqrt(2),1.32*sqrt(2)),
                    (edge/2,edge/2),(0,edge),(0,20.31 if i==3 else 15.9),
                    (3.33,20.31 if i==3 else 15.9),(3.33,10.36)]
            poly=[rot(xr(x*sign,y),Q/2) for x,y in coords[::-sign]]
            prism(s,"walk",[(p.x,p.y) for p in poly],SECOND-.285,SECOND)
        for sign in (-1,1):
            p=rot(xr(sign*3.443,10.33,SECOND-.512),Q/2)
            q=rot(xr(sign*3.443,23.26,SECOND-.512),Q/2)
            beam(s,"brackets",p,q,.201,.453)
        finish(s,"lower-observatory",root,az=Q*i)
    k,r,z="open-observatory",13.35,120.481
    s=skin()
    for i in (-1,1):
        slab(s,"walk",i*(r+2.64)*.5,0,z-.17,r-2.64,2*r,.34)
        slab(s,"walk",0,i*(r+2.64)*.5,z-.17,5.28,r-2.64,.34)
        for x in seq(2.79,r,8):slab(s,"brackets",x*i,0,z-.697,.227,2*r,.796)
    finish(s,k,root)

# Assembly: terrasse
def waterside(s,p,q):
    # The two superimposed glass panels are 1.00 and 1.50 m high.
    n=(q-p).cross(UP).normalized()
    off=2.5*UP-.49*n
    beam(s,"brun0",p,p+off,.057,.103,n)
    beam(s,"angles",p+off,q+off,.084)
    beam(s,"brun0",p+.4*off,q+.4*off,.035,.047,n)
    beam(s,"brackets",p-.14*UP,q-.14*UP,.236,.33,n)
    for u,v in ((0.,.4),(.4,1.)):
        gpanel(s,"parapet",p+u*off,q+u*off,p+v*off,q+v*off,n,.026)
    for v in (p,q):rod(s,"chrome",v+.36*off,v+1.07*UP+n*.088,.022,7)
    rod(s,"chrome",p+1.07*UP+n*.088,q+1.07*UP+n*.088,.03,10)
def glassrail(s,a,b,count):
    for i in range(count):
        waterside(s,lerp(a,b,i/count),lerp(a,b,(i+1)/count))
def terrasse(root):
    palette()
    paint("parapet","8ba6b3",.31,.13,.211)
    paint("walkable","879fa2",.51,.15,.391)
    s=skin()
    z=FIRST
    inn=15.38
    edge=32.16
    slab(s,"walk",0,(inn+edge)*.5,z-.169,2*inn,edge-inn,.338)
    # Diagonal hoistway in the corner of the public floor.
    outer=[xr(inn,edge),xr(edge,edge),xr(edge,inn),xr(inn,inn)]
    shape=[rot(xr(x,r),Q/2) for x,r in ((-3.47,40.41),(3.47,40.41),(3.47,27.64),(-3.47,27.64))]
    for i in range(4):
        j=(i+1)%4
        prism(s,"walk",[(v.x,v.y) for v in (outer[i],outer[j],shape[j],shape[i])],z-.34,z)
        beam(s,"brackets",shape[i]+(z-.398)*UP,shape[j]+(z-.398)*UP,.19,.65)
    prism(s,"walk",[(9.51,-inn),(inn,-inn),(inn,-9.51)],z-.31,z)
    wheel(s,"promenade-slab",root)
    s=skin()
    glassrail(s,xr(9.51,inn,z),xr(inn,9.51,z),9)
    for sign in (-1,1):
        for i in range(7):
            slab(s,"brun0",sign*12,32.263+i*.274,z-(i+.5)*1.16/7,4.55,.281,.174)
        for i in range(4):
            p=xr(sign*9.62,32.2+.65*i,z-.381*i)
            rod(s,"angles",p-.09*UP,p+.989*UP,.039)
        beam(s,"angles",xr(9.62*sign,32.2,z+.986),xr(9.62*sign,34.157,z-.155),.073)
    for x in seq(-15.3,15.3,42):
        beam(s,"brackets",xr(x,inn,z-.517),xr(x,edge,z-.517),.097,.381)
        beam(s,"brun0",xr(x,inn,z+.004),xr(x,edge,z+.004),.018,.009)
    for r in seq(inn+1,32.16,11):
        beam(s,"brackets",xr(-inn,r,z+.004),xr(inn,r,z+.004),.018,.009)
    for a,b in ((-32.16,-14.31),(-9.62,9.62),(14.31,32.16)):
        for x in circle(a,b,15):rod(s,"angles",xr(x,32.11,z),xr(x,32.11,z+1.14),.04)
        for h in (.18,.55,.82,1.14):
            rod(s,"brun0",xr(a,32.11,z+h),xr(b,32.11,z+h),.032)
    wheel(s,"first-deck",root)
    s=skin()
    for i in range(4):
        extra=skin()
        if i!=3:slab(extra,"walk",0,37.935,z-.171,6.94,4.95,.342)
        else:
            slab(extra,"walk",0,35.008,z-.17,6.94,1.01,.34)
            slab(extra,"walk",0,39.84,z-.17,6.94,1.138,.34)
        finish(extra,"lift-apron",root,az=Q*i+Q/2)
    # Four short glazed projections separated by the chamfered corners.
    left=xr(-9.51,inn,z)
    right=xr(9.51,inn,z)
    glassrail(s,left,xr(-7.6,inn,z),2)
    glassrail(s,xr(7.6,inn,z),right,2)
    for i in range(16):
        x,y=[7.60*(j/8-1) for j in (i,i+1)]
        a,b=[xr(u,inn-1.994*(1-(u/7.60)**2)**.83,z) for u in (x,y)]
        p,q=xr(x,inn,z),xr(y,inn,z)
        waterside(s,a,b)
        strip=[p,q]
        if i!=15:strip.append(b)
        if i:strip.append(a)
        prism(s,"walkable",[(u.x,u.y) for u in strip],z-.055,z)
        for r in (.11,.89):beam(s,"brass-trim",lerp(a,p,r),lerp(b,q,r),.031,.014)
        if i:
            t=a-.196*UP
            beam(s,"brackets",t,p-.196*UP,.095,.231)
            stroke(s,"brun0",curve([t,t+1.6*F-.165*UP,p+.94*F-1.78*UP,p-2.6*UP],12),.082)
    wheel(s,"glass-floor",root)

# Assembly: pavillons
def envelope(x,v,d):
    return xr(x*(13.48-1.12*v),18.29+12.971*d+(1-2*d)*2.18*(1-x*x)*sin(v*pi)-v*.46,
              FIRST+v*8.31)
def pavillons(root):
    palette()
    paint("hall-glass","79949d",.47,.205,.52)
    s=skin()
    # Raked ruby frames and skew diamond lights. The concavity is greatest
    # halfway up the entry facade, and dies away into straight red jambs.
    for d in (0,1):
        n=F*(d*2-1)
        for j in range(16):
            x=(j-8)/8
            y=x+.125
            for i in range(8):
                p,q=envelope(x,i/8,d),envelope(y,i/8,d)
                a,b=envelope(x,(i+1)/8,d),envelope(y,(i+1)/8,d)
                gpanel(s,"hall-glass",p,q,a,b,n,.057)
                beam(s,"reveal",p,a,.071,.147,n)
                beam(s,"reveal",p,q,.049,.083,n)
                if i>=3 or abs(j-7.5)>1.51:
                    u,t=(p,b) if (i+j)%2==0 else (q,a)
                    beam(s,"brackets",u,t,.063,.144,n)
                    rod(s,"chrome",u-.096*n,u+.102*n,.043,8)
                if i==7:
                    beam(s,"rouge",a,b,.578,.57,n)
                    beam(s,"wine",a+.33*UP,b+.33*UP,.083,.524,n)
                    beam(s,"rouge",p,q,.09,.19,n)
                if i==0:beam(s,"wine",p,q,.47,.191,n)
        for sign in (-1,1):
            beam(s,"rouge",envelope(sign,0,d),envelope(sign,1,d),.786,.648,n)
            for f in (.25,.76,1.39):
                x=sign*f
                beam(s,"chrome",xr(x,18.65+d*12.21,FIRST),xr(x,18.65+d*12.21,FIRST+2.63),.095)
    for j in (-1,1):
        for i in range(19):
            a,b=i/19,(i+1)/19
            n=j*X
            p,q=envelope(j,0,a),envelope(j,0,b)
            l,r=envelope(j,1,a),envelope(j,1,b)
            gpanel(s,"wine" if i%4==0 else "rouge",p,q,l,r,n,.143)
            beam(s,"rouge",p+n*.038,l+n*.038,.092,.124,n)
            beam(s,"rouge",l,r,.594,.416,n)
            for z in (.178,.56,.925):
                beam(s,"rouge",lerp(p,l,z),lerp(q,r,z),.041,.195,n)
    z=FIRST+8.31
    slab(s,"rouge",0,24.318,z,24.92,13.15,.242,.051)
    for x in seq(-12.31,12.31,51):slab(s,"wine",x,24.318,z+.129,.034,12.851,.045)
    for x in seq(-12,12,13):
        slab(s,"oak",x,24.54,z-.307,.251,12.61,.471,.046)
        for d in (-1,1):
            beam(s,"wine",xr(x,24.54+5.66*d,FIRST),xr(x,24.54+4.365*d,z-.265),.184)
        for r in seq(20.,29.,6):slab(s,"led",x,r,z-.561,.09,.341,.034)
    # Rooftop thermal/photovoltaic strips and low mechanical screens.
    for i in range(2):
        for j in range(16):
            p=(j-8)*1.443
            slab(s,"anodised",p,23.06+2.29*i,z+.204,1.426,2.21,.108)
            slab(s,"spandrel",p,23.06+2.29*i,z+.263,1.348,2.153,.021)
            for u in range(5):slab(s,"zinc",p,22.345+2.29*i+.36*u,z+.275,1.343,.01,.009)
    first=finish(s,"eiffel-pavilion",root,az=Q)
    repeat(first,root,az=pi,name="madame-brasserie")
    repeat(first,root,az=Q*3,name="ferrie-pavilion")
    s=skin()
    for i in range(10):
        for j in range(13):
            x,r=(i-4.5)*2.15,21.84+j*.61
            slab(s,"wine",x,r,FIRST+.421,.58,.409,.166,.051)
            slab(s,"rouge",x,r+.195,FIRST+.707,.581,.096,.491,.044)
            for k in (-1,1):slab(s,"zinc",x+k*.24,r,FIRST+.197,.056,.281,.36)
    finish(s,"salon-gustave",root,az=Q)
    s=skin()
    for x in seq(-10,10,8):
        for r in (21.09,24.21,27.23):
            p=xr(x,r,FIRST)
            drum(s,"brackets",.074,0,.748,10,p)
            drum(s,"oak",.681,.739,.811,24,p,.021)
            for a in seq(0,tau,4):
                u=p+Vector(radial(a,.934,0))
                box(s,"wine",u+.465*UP,(.5,.477,.121),a,.029)
                box(s,"rouge",u+Vector(radial(a,.185,.7)),(.5,.113,.45),a,.038)
                for k in (-1,1):box(s,"brackets",u+Vector(radial(a,0,.247,k*.18)),(.059,.4,.436),a)
    finish(s,"brasserie",root,az=pi)
    s=skin()
    slab(s,"brackets",0,24.63,FIRST+4.201,21.28,8.86,.24)
    for j in (-1,1):
        slab(s,"wine",0,24.63+j*4.34,FIRST+4.776,21.21,.21,.943)
    for i in range(15):
        slab(s,"brackets",0,20.01,FIRST+4.41+i*.174,19.72,.21,.057)
    finish(s,"ferrie-cinema",root,az=3*Q)

# Assembly: escaliers
def escaliers(root):
    palette()
    finishes.update({"nosings":("b49253",.43,.46),"walk-plate":("695843",.21,.59)})
    # Public riser totals and combined stair count are documented. The
    # individual flights, turn platforms and handrails are inferred.
    groups=(("sud-327",0,FIRST,327,18,2.138,1.15),
            ("sud-347",FIRST,SECOND,347,16,2.201,.898),
            ("summit-lobby",SECOND,120.481,30,3,1.236,.815),
            ("summit-stair",120.481,THIRD,961,88,1.236,.815))
    for section,(part,z0,z1,count,flights,w,b) in enumerate(groups):
        par=node(part,root,az=-Q/2 if section<2 else 0,risers=count)
        treads=skin()
        rails=skin()
        prev=0
        dh=(z1-z0)/count
        for i in range(flights):
            first=round(count*i/flights)
            last=round(count*(i+1)/flights)
            m=last-first
            start=z0+first*dh
            end=z0+last*dh
            level=(start+end)*.5
            direct=(-1)**(i+(1 if section==3 else 0))
            if section<=1:
                o,g=trace(level)
                r=(o+g)/sqrt(2)+(3.243 if section==0 else 2.492)
                pad=1.034
            else:
                r=-.589 if direct==1 else -1.611
                pad=.756
            a=xr(-direct*w,r,start)
            c=xr(direct*w,r,end)
            for j in range(m):
                p=lerp(a,c,(j+.5)/m)+UP*(dh*.5)
                box(treads,"walk-plate",p-.034*UP,(w*2/m+.001,b,.068))
                # One brass anti-slip strip per actual tread.
                box(treads,"nosings",p-X*direct*(w/m-.024)+UP*.006,(.043,b-.042,.015))
                for h in (-1,1):
                    box(treads,"angles",p+h*w*.49/m*X+.002*UP,(.012,b-.04,.009))
                if j%2==0:
                    for sign in (-1,1):
                        q=p+b*.491*sign*F
                        rod(rails,"brun1",q-.097*UP,q+1.033*UP,.02,8)
            for side in (-1,1):
                u=a+side*(b/2+.011)*F
                v=c+side*(b/2+.011)*F
                beam(rails,"brun1",u-.072*UP,v-.072*UP,.083,.226,UP)
                for h in (.27,.65,1.061):
                    rod(rails,"angles",u+h*UP,v+h*UP,.03 if h>1 else .017,8)
            if i:
                span=abs(prev-r)+b
                x=-direct*(w+.5*pad)
                slab(rails,"brun1",x,(r+prev)/2,start-.086,pad,span,.162)
                p=xr(x-direct*pad/2,min(r,prev)-b/2,start)
                q=xr(x-direct*pad/2,max(r,prev)+b/2,start)
                for v in (p,q,(p+q)*.5):
                    rod(rails,"brun0",v,v+1.083*UP,.039)
                for h in (.32,.653,1.056):
                    rod(rails,"angles",p+h*UP,q+h*UP,.029)
                    for v in (p,q):rod(rails,"angles",v+h*UP,v+h*UP+direct*X*pad,.026)
            if section<2 and (i==0 or i==flights-1):
                x=direct*(w+.512)*(-1 if i==0 else 1)
                z=start if i==0 else end
                if z>0:slab(rails,"brun0",x,r,z-.108,1.022,3.21,.183)
            if section>=2 and (i==0 or i==flights-1):
                x=direct*(w+.741)*(-1 if i==0 else 1)
                z=start if i==0 else end
                slab(rails,"brun1",x,r,z-.093,1.481,1.011,.179)
            prev=r
        if section==0:
            rails["v"]=[(x,y,max(0.,z)) for x,y,z in rails["v"]]
        finish(treads,"stair-flights",par,risers=count)
        finish(rails,"stair-carriage",par)
    s=skin()
    # Fragment of the decommissioned spiral exhibited on the first floor.
    p=xr(-18.32,25.68,FIRST)
    drum(s,"rouge",.211,0,3.957,26,p,.028)
    for i in range(18):
        a=i*tau/16
        h=i*.171+.151
        q=p+Vector(radial(a,.762,h))
        box(s,"rouge",q,(.345,1.17,.086),a,.012)
        v=p+Vector(radial(a,1.292,h))
        t=p+Vector(radial(a+tau/16,1.292,h+.171))
        rod(s,"wine",v,v+1.019*UP,.021)
        rod(s,"rouge",v+1.019*UP,t+1.019*UP,.034)
        for j in range(1,4):
            u=lerp(v,t,j/4)
            rod(s,"rouge",u,u+1.013*UP,.012,6)
    finish(s,"historic-stair-fragment",root)

# Assembly: maconnerie
def footing(s,other):
    # Ground intersection 23.76 m across, plate V. Moulded stone courses
    # return around the exposed pair of faces. Leave the shaft hollow.
    profile=[(0,62.5),(.21,62.5),(.36,62.36),(.41,62.25),(.58,62.25),
             (.682,62.087),(1.92,61.29),(2.01,61.32),(2.267,61.47),
             (2.511,61.47),(2.706,61.305),(2.814,61.159),(3.06,60.85),
             (3.124,60.755),(3.58,59.897),(3.877,59.417),(4.18,59.129),
             (4.597,58.886),(4.672,59.021),(4.964,59.021),(5.14,58.902),
             (5.31,58.669),(5.595,58.48),(5.764,58.45)]
    for i,((z,r),(a,h)) in enumerate(zip(profile,profile[1:])):
        kn="block" if i in (5,13,16) else "dressed"
        pts=[]
        for height,dist in ((z,r),(a,h)):
            x=101.24-dist
            row=[xr(x,dist,height),xr(dist,dist,height),xr(dist-.562,dist-.562,height),xr(x,dist-.562,height)]
            pts.append([xr(-p.y,p.x,p.z) for p in row[::-1]] if other else row)
        loft(s,kn,pts,caps=True,smooth=False)
        if a-z>.214:
            for j in seq(-1,1,13):
                u=xr(50.62+j*(r-50.66),r,z)
                v=xr(50.62+j*(h-50.66),h,a)
                if other:u,v=xr(-u.y,u.x,u.z),xr(-v.y,v.x,v.z)
                beam(s,"block",u,v,.024)
    for i in range(2):
        for j in range(16-i):
            x=39.77+.69*i+1.435*j
            r=61.84-.39*i
            p=xr(x,r,.996+.606*i)
            if other:p=xr(r,x,p.z)
            box(s,"dressed" if (j+i)%4 else "block",p,(1.396,.296,.542),Q if other else 0,.052)
def maconnerie(root):
    palette()
    finishes.update({"jaune":("ecae37",.29,.433)})
    s=skin()
    for i in (0,1):footing(s,i)
    for z,w,h in ((.184,5.231,.368),(.524,4.987,.333),(.91,4.621,.461),
                  (1.36,4.478,.451),(1.82,4.218,.49),(2.387,4.438,.653),
                  (2.862,4.237,.313),(3.441,3.984,.864),(4.172,3.792,.611),
                  (4.883,3.582,.829),(5.497,3.883,.412)):
        # Concave court returns around the inner shoe. Project beyond the
        # station doors only below the chamfer line of the doubled sill.
        c=40.491+z*.072
        slab(s,"dressed" if z>1 else "block",c,c,z,w,w,h,.046)
        for i in (0,1):
            p=xr(58.43-z*.076,c) if i==0 else xr(c,58.43-z*.076)
            box(s,"dressed",p+UP*z,(w*.91,w,h),0,.048)
    for i in range(7):
        z=i*.429+.273
        for j in (0,1):
            p=xr(38.98,43.25) if not j else xr(43.25,38.98)
            box(s,"dressed" if i%2 else "block",p+z*UP,(4.542,2.67,.426),Q*j,.054)
    for j in (0,1):
        a=xr(40.872,41.233) if j else xr(41.233,40.872)
        for k in range(14):
            p=a-X*(1.492 if not j else .957)-F*(1.492 if j else .957)
            box(s,"brackets",p+UP*(4.12+k*.081),(.126,1.342,.055),j*Q)
    wheel(s,"masonry-foot",root)
    s=skin()
    # The shoe datum on plate III is not the outside of the stonework.
    for r in (43.20,58.20):
        for x in (43.2,58.2):
            slab(s,"dressed",x,r,.246,3.792,3.792,.492,.066)
            loft(s,"block",[[xr(x+i*w,r+j*w,z) for i,j in ((1,-1),(-1,-1),(-1,1),(1,1))]
                            for z,w in ((.482,1.82),(1.728,1.239))],smooth=False,caps=True)
            for z,w,h in ((1.791,2.611,.226),(1.979,2.405,.182),(2.139,2.473,.193)):
                slab(s,"dressed",x,r,z,w,w,h,.031)
            plate=skin()
            slab(plate,"brackets",0,0,-.128,1.80,1.80,.256,.031)
            slab(plate,"ombre",0,0,.077,1.24,1.24,.154,.041)
            for i in (-1,1):
                for j in (-1,1):
                    p=xr(i*.671,j*.671)
                    drum(plate,"brun0",.149,-.053,.092,8,p,.016)
                    drum(plate,"angles",.082,.09,.212,10,p,.013)
            bearing=finish(plate,"cast-shoe",root,xr(x,r,2.5))
            for i in (1,2,3):repeat(bearing,root,rot(xr(x,r,2.5),Q*i),az=Q*i)
            beam(s,"brackets",xr(x,r,2.32),xr(x-.396,r-.396,3.152),1.117,1.158)
    wheel(s,"anchor-plinths",root)
    # Seats for the two springers on either side of the two inward faces.
    s=skin()
    for j in (0,1):
        for u in (43.384,58.384):
            x,r=(u,36.31) if j else (36.31,u)
            for z,w,h,k in ((.159,3.97,.318,"block"),(.423,3.734,.252,"dressed"),
                            (.728,3.395,.368,"dressed"),(1.15,3.056,.523,"block"),
                            (1.653,3.074,.469,"dressed"),(2.104,2.98,.441,"block"),
                            (2.413,3.286,.185,"dressed"),(2.805,3.416,.581,"dressed"),
                            (3.248,3.201,.32,"block"),(3.534,2.225,.325,"dressed")):
                slab(s,k,x,r,z,w,w,h,.033)
            p=xr(x,r)
            slab(s,"brun0",x,r,3.739,1.27,1.27,.355,.047)
            q=p+pt(0,-4.821) if j else p+pt(4.821,0)
            beam(s,"dressed",p+UP*1.295,q+UP*1.295,2.569,2.571)
    wheel(s,"springer-base",root)
    # Frontage of the lift stations. Two inward faces meet at the diagonal.
    gates=set()
    for i,word in enumerate(("EST","NORD","OUEST","SUD")):
        az=i*Q
        for side in (0,1):
            part=skin()
            # Model in the outward-facing frame. Front is the inner court.
            slab(part,"brackets",0,0,1.836,13.179,.418,3.672)
            for x in seq(-6.29,6.29,8):
                slab(part,"bleu",x,.243,1.607,1.491,.127,2.89)
                slab(part,"anodised",x-.76,.359,1.671,.067,.09,2.96)
                slab(part,"brun0",x,.331,.411,1.52,.132,.575)
                slab(part,"chrome",x,.36,1.076,.905,.071,.043)
            for h,w,d,r in ((3.56,15.12,.52,.19),(3.841,15.359,.656,.173),(5.712,14.68,.48,.18)):
                slab(part,"dressed",0,0,h,w,d,r,.03)
            slab(part,"dressed",0,-.448,4.808,14.756,.688,1.789,.071)
            for x in seq(-7.1,7.1,9):
                slab(part,"block",x,-.084,4.777,.026,.064,1.668)
            for k in (-1,1):
                slab(part,"block",k*6.985,-.16,1.819,1.013,1.203,3.632,.044)
                slab(part,"brun0",k*6.29,.644,2.948,.239,2.573,.349)
                beam(part,"brackets",xr(k*6.29,.18,3.747),xr(k*6.29,2.087,2.922),.065)
            slab(part,"ombre",0,.237,3.738,12.736,.21,.621,.042)
            legend(part,"led","PILIER_"+word,0,.353,3.547,.046)
            for a in range(16):
                slab(part,"jaune" if a<8 or i==3 else "rouge",(a-7.5)*.793,1.128,3.167,.779,2.337,.108)
            for dx,text in ((-3.16,"ESCALIER" if i==3 else "ACCES"),(3.16,"BILLETS")):
                slab(part,"ombre",dx,2.271,3.033,6.279,.121,.304,.025)
                legend(part,"led",text,dx,2.341,2.938,.021)
            for x in seq(-5.734,5.734,7):
                p=xr(x,2.962)
                drum(part,"gasket",.183,0,.058,16,p,.018)
                drum(part,"anodised",.047,.036,1.042,12,p)
                drum(part,"zinc",.071,.916,1.038,12,p,.016)
                if abs(x)>1:
                    for _ in range(4):
                        q=p+1.899*F
                        drum(part,"gasket",.173,0,.052,12,q,.012)
                        drum(part,"anodised",.042,.041,1.028,12,q)
                        drum(part,"zinc",.056,.916,1.056,12,q,.012)
                        beam(part,"brackets",p+.979*UP,q+.979*UP,.018,.063)
                        p=q
            p=xr(50.644,39.792) if side==0 else xr(39.792,50.644)
            gate=finish(part,"station-doors",root,rot(p,az),az+(pi if side==0 else -Q))
            gates.add((round(gate.location.x,3),round(gate.location.y,3)))
        sign=skin()
        slab(sign,"brackets",0,0,1.396,1.758,.32,2.778,.09)
        slab(sign,"jaune",0,.163,1.448,1.58,.098,2.309,.027)
        legend(sign,"ombre",word,0,.229,1.969,.029)
        for j in range(7):slab(sign,"brackets",0,.221,.722+.122*j,1.03+.161*(j%3),.021,.032)
        finish(sign,"pillar-guide",root,rot(xr(41.741,37.012),az),az+pi)
    if len(gates)!=8:raise ValueError("Two distinct inward station fronts per pier")

# Assembly: ascenseurs
def way(z):
    # In a diagonal plane the lower hydraulic run follows ~54 degrees,
    # then ~74, with a smooth change of grade just below the first floor.
    d=z-55.72
    return 71.35-.72654*z+.4398*(d if d>4 else (0 if d<-4 else (d+4)**2/16))
def cabin(s,k,x,r,z,w,d,h):
    slab(s,"brackets",x,r,z-.148,w+.161,d+.156,.302,.082)
    slab(s,k,x,r,z+h*.5,w,d,h,.125)
    slab(s,"ombre",x,r,z+h-.092,w+.112,d+.074,.105,.031)
    slab(s,k,x,r,z+h+.032,w+.159,d+.198,.108,.041)
    for sign in (-1,1):
        for y in seq(-.364,.364,4):
            slab(s,"bleu",x+y*w,r+sign*d/2,z+h*.533,w*.165,.085,h*.616,.033)
            slab(s,"angles",x+y*w,r+sign*d/2,z+h*.189,w*.183,.112,.045)
        for y in seq(-.385,.385,3):
            slab(s,"bleu",x+sign*w/2,r+d*y,z+h*.533,.095,d*.196,h*.616,.026)
        for u in (-1,1):
            slab(s,k,x+sign*w*.487,r+u*d*.489,z+h*.5,.112,.113,h-.085)
        slab(s,"brackets",x+sign*w*.47,r,z-.263,.193,d+.408,.262)
def ascenseurs(root):
    palette()
    finishes.update({"jaune":("ef9c1f",.38,.32),"vermillon":("b62e21",.44,.296)})
    paint("kiosk","9db3bb",.45,.18,.53)
    for i,label in enumerate(("est","nord","ouest","sud")):
        a=i*Q+Q/2
        track=node(label+"-incline",root,az=a)
        r=skin()
        cars=skin()
        lane=2.12 if i!=3 else 2.359
        for x in (-lane,lane):
            for z0,z1 in zip((0,14,28,42,51,53,55,57,59,61,74,88,103),
                             (14,28,42,51,53,55,57,59,61,74,88,103,120)):
                p,q=xr(x,way(z0),z0),xr(x,way(z1),z1)
                # Three-piece running rail and cable trough.
                for dx,t,w,h,k in ((0,0,.372,.526,"brackets"),(0,-.259,.436,.079,"brun0"),
                                    (0,-.344,.161,.135,"chrome"),(.32,.009,.081,.078,"cable")):
                    off=dx*X+t*F
                    beam(r,k,p+off,q+off,w,h)
                for f in (-1,1):
                    shift=(f*.31)*X-.462*F
                    rod(r,"cable",p+shift,q+shift,.034)
                studrow(r,p+X*.193,q+X*.193,X,ceil((z1-z0)/.294),.031)
            for z in seq(1.,115.,49):
                slab(r,"brun1",x,way(z),z,.538,.559,.143)
                p=xr(x,way(z),z)
                rod(r,"brun1",p-.392*X,p+.392*X,.143,12)
                rod(r,"angles",p+.016*X,p+.402*X,.088,10)
        for z in seq(.75,116.,55):
            beam(r,"brun1",xr(-lane,way(z)+.224,z),xr(lane,way(z)+.224,z),.188,.247)
        for z,sz,g in FRAME[2:13]:
            for j in (-1,1):
                a0=xr(j*lane,way(z),z)
                a1=xr(j*(sz-g)/sqrt(8),(g+sz)/sqrt(8),z)
                beam(r,"brackets",a0,a1,.234,.319)
        if i==3:
            for z in circle(0,116,56):
                p=xr(0,way(z),z)
                q=xr(0,way(min(117,z+2.072)),min(117,z+2.072))
                beam(r,"brackets",p,q,.317,.427)
            for y,z in ((-1.15,14.32),(1.15,76.89)):
                cabin(cars,"brun1",y,way(z)-1.882,z,2.016,2.266,2.69)
        else:
            k="vermillon" if i==1 else "jaune" if i==0 else "rouge"
            z=(39.72,6.84,78.82)[i]
            for lev in (z,z+3.04):cabin(cars,k,0,way(lev)-1.774,lev,3.817,2.469,2.764)
        for s in (r,cars):
            s["v"]=[(x,y,max(0.,z)) for x,y,z in s["v"]]
        finish(r,"inclined-guides",track)
        finish(cars,"funicular-cars",track)
        s=skin()
        # Sheaves, wing plates and spindle below the return landing.
        for sign in (-1,1):
            p=xr(sign*1.584,way(110.19)-.713,110.19)
            rod(s,"brackets",p-X*.464,p+X*.464,.222,18)
            for u in (-1,1):
                ringpath=[p+X*(u*.119)+1.461*(F*cos(t)+UP*sin(t)) for t in circle(0,tau,63)]
                tube(s,"jaune",ringpath,.118,9,False)
                for t in seq(0,tau,16):
                    beam(s,"jaune",p+X*(u*.119),p+X*(u*.119)+1.46*(F*cos(t)+UP*sin(t)),.107)
            for j in (-1,1):
                u=p+j*X*.387
                for t in (-1,1):beam(s,"brackets",u,u-2.311*UP+t*F*1.36,.179)
        finish(s,"return-sheaves",track)
    s=skin()
    # Three glass lift shelters. The south stair arrival is left open.
    z=FIRST
    for j in range(12):
        a,b=(j-6)*.562,(j-5)*.562
        p,q=xr(a,26.86,z),xr(b,26.86,z)
        u,v=xr(a+.696,28.274,z+3.237+a*.258),xr(b+.696,28.274,z+3.237+b*.258)
        beam(s,"rouge",p,u,.087,.115,F)
        gpanel(s,"kiosk",q,p,v,u,-F,.065)
        beam(s,"rouge",u,v,.206,.303,F)
        beam(s,"wine",p+1.74*UP+.765*F,q+1.74*UP+.765*F,.172,.145,F)
        gpanel(s,"kiosk",u,v,u+2.98*F,v+2.98*F,UP,.063)
    for x in (-.839,.839):slab(s,"rouge",x,27.1,z+1.159,.151,.756,2.32)
    slab(s,"rouge",0,27.1,z+2.236,1.781,.819,.182)
    for x in (-3.372,3.372):
        p=xr(x,26.86,z)
        u=xr(x+.696,28.274,z+3.237+x*.258)
        gpanel(s,"kiosk",p,p+3.119*F,u,u+2.98*F,X,.049)
        beam(s,"rouge",u,u+2.98*F,.146,.201)
    ref=finish(s,"lift-pagoda",root,az=Q/2)
    for i in (1,2):repeat(ref,root,az=Q*i+Q/2)
    # Twin double-deck upper cars. The service stair occupies the rear
    # of the opening, between the four wind-bracing frames.
    s=skin()
    for dx in (-2.104,0,2.104):
        for d in (.06,1.995):
            slab(s,"brackets",dx,d,195.93,.119,.129,160.50)
            slab(s,"angles",dx,d,195.93,.179,.093,160.5)
        for t in seq(SECOND,THIRD,79):
            beam(s,"brun2",xr(dx,.06,t),xr(dx,1.995,t),.122)
            beam(s,"brun2",xr(dx,.06,t-1),xr(dx,1.995,t+1),.087)
    for dx in (-1.055,1.055):
        for y in seq(.87,1.27,5):rod(s,"cable",xr(dx,y,118.),xr(dx,y,283.21),.019,6)
    finish(s,"duolift-rail",root)
    for dx,h in ((-1.055,150.218),(1.055,232.171)):
        s=skin()
        for z in (h,h+2.811):cabin(s,"jaune",dx,.996,z,1.813,1.638,2.649)
        finish(s,"duolift",root)
    s=skin()
    # Do not fill the opening of the intermediate transfer framework.
    for depth in (195.93,198.67):
        prism(s,"brun1",[(-8.209,-8.209),(8.209,-8.209),(2.36,-2.36),(-2.36,-2.36)],depth-.194,depth)
    for x in seq(-8.213,8.213,28):
        slab(s,"brun1",x,8.199,196.68,.042,.068,1.513)
        for h in (196.99,197.39):slab(s,"angles",x,8.218,h,.593,.051,.068)
    for x in seq(-7.81,7.81,8):
        beam(s,"brun1",xr(x,8.16,195.93),xr(x*.72,7.27,193.41),.201)
    wheel(s,"transfer-deck",root)

# Assembly: campanile
def octagon(r,x,z):
    return [rot(xr(n*x,r,z),a) for a in (0,Q,pi,3*Q) for n in (-1,1)]
def window_bay(s,p,q):
    n=(q-p).cross(UP).normalized()
    for v in (p,(p+q)*.5):
        beam(s,"brun2",v,v+UP*2.515,.092,.115,n)
    beam(s,"brun2",p+.589*UP,q+.589*UP,1.173,.113,n)
    beam(s,"brun2",p+2.36*UP,q+2.36*UP,.217,.223,n)
    gpanel(s,"fenetre",p+1.113*UP,q+1.113*UP,p+2.273*UP,q+2.273*UP,n,.046)
    beam(s,"brackets",p+.116*n+1.133*UP,q+.116*n+1.133*UP,.083,.237,n)
    beam(s,"brackets",p+1.892*UP,q+1.892*UP,.063,.096,n)
    # Wire enclosure of the small open upper terrace.
    p0=p+2.58*UP
    p1=p0+UP*2.17
    p2=p0+UP*2.771-.364*n
    p3=p0+UP*3.046-.972*n
    tube(s,"brun2",curve([p0,p1,p2,p3],9),.035,8)
    for h in (0,.25,1.071,2.1,2.91):
        a=UP*h-n*max(0,h-2.13)*.72
        beam(s,"brun2",p0+a,p0+a+q-p,.083)
    for f in seq(0,1,15):
        a=(q-p)*f
        stroke(s,"cable",[p0+a,p1+a,p2+a,p3+a],.009)
    for h in seq(.13,2.71,22):
        u=UP*h-n*max(0,h-2.16)*.54
        beam(s,"cable",p0+u,p0+u+q-p,.008)
def campanile(root):
    palette()
    paint("fenetre","89a1b4",.63,.169,.66)
    s=skin()
    for x in (-4.97,4.97):
        # A 7.207 m cantilever console, swept cap and narrow girder.
        pts=[xr(x,5.07+3.195*(1-cos(t)),THIRD-7.207+6.734*sin(t)) for t in circle(0,Q,36)]
        stroke(s,"brun2",pts,.204,.465,X)
        for j in (-1,1):
            off=X*j*.172
            edge=[v+off for v in pts]
            for a,b in zip(edge,edge[1:]):
                p=xr(a.x,5.0,a.z)
                q=xr(b.x,5.0,b.z)
                gpanel(s,"brun2",a,p,b,q,X,.054)
                head(s,a+X*.078*j,X*j,UP,.031)
        for z in circle(269.6,275.025,6):
            t=asin((z-THIRD+7.207)/6.734)
            r=5.07+3.195*(1-cos(t))
            slab(s,"brun2",x,(r+5.013)/2,z,.287,r-4.96,.161)
        for j in (-1,1):
            beam(s,"brun2",xr(x,5.092,275.671),xr(x+j*.227,8.136,275.79),.298)
        # Folded inspection ladder under the corner of the platform.
        for dx in (-.318,.318):rod(s,"angles",xr(x+dx,5.516,262.69),xr(x+dx,5.516,270.69),.036,8)
        for z in seq(262.69,270.69,26):
            beam(s,"angles",xr(x-.323,5.516,z),xr(x+.323,5.516,z),.039)
            if z<264.1:beam(s,"brun2",xr(x,5.516,z),xr(x,5.,z),.08)
    wheel(s,"summit-console",root)
    shape=octagon(8.30,5.,THIRD)
    s=skin()
    for i,p in enumerate(shape):
        q=shape[(i+1)%8]
        n=(q-p).cross(UP).normalized()
        for h,w,d,k in ((-.49,.8,.268,"brun2"),(-.076,.16,.363,"brackets"),
                        (2.53,.164,.292,"brun2"),(2.741,.193,.273,"angles")):
            beam(s,k,p+h*UP,q+h*UP,w,d,n)
        count=10 if i%2==0 else 5
        for j in range(count):window_bay(s,lerp(p,q,j/count),lerp(p,q,(j+1)/count))
        if i%2:
            a=(p+q)*.5
            rod(s,"brackets",a-.173*UP,a-.15*UP+n*.827,.072)
            rod(s,"cable",a-.15*UP+n*.827,a+1.674*UP+n*1.949,.027)
    finish(s,"observation-cage",root)
    s=skin()
    for i in range(4):
        a,b,c=shape[i*2:i*2+2]+[shape[(2*i+2)%8]]
        u=rot(xr(-2.658,2.658,THIRD),Q*i)
        v=rot(xr(2.658,2.658,THIRD),Q*i)
        prism(s,"brun2",[(p.x,p.y) for p in (a,b,c,v,u)],THIRD-.51,THIRD)
    finish(s,"third-deck",root)
    s=skin()
    prism(s,"brun2",[(p.x,p.y) for p in shape],THIRD+2.451,THIRD+2.58)
    finish(s,"third-terrace",root)
    s=skin()
    for x in seq(-4.96,4.96,9):
        slab(s,"warm-glass" if abs(x)<3.9 else "brun2",x,5.19,280.119,1.096,.127,2.723)
        slab(s,"angles",x-.548,5.26,280.15,.102,.147,2.831)
        for h in (278.838,279.562,281.111,281.427):
            slab(s,"brackets",x,5.273,h,1.112,.078,.125)
    for x in seq(-4.81,4.81,5):
        p=xr(x,7.15,278.71)
        drum(s,"brackets",.131,0,.92,10,p,.029)
        drum(s,"brun2",.258,0,.12,12,p,.026)
        u=p+.98*UP
        for t in (-1,1):
            base=u+.092*t*X
            rod(s,"brackets",base-F*.256,base+F*.115,.077,12)
            rod(s,"angles",base+F*.045,base+F*.192,.094,12)
            rod(s,"vision",base+F*.166,base+F*.202,.066,12)
    wheel(s,"eiffel-apartment",root)
    s=skin()
    for x in seq(-4.57,4.57,8):
        beam(s,"brun2",xr(x,5.326,281.429),xr(x+1.22,5.326,285.496),.16)
        beam(s,"brun2",xr(x,5.326,285.496),xr(x+1.22,5.326,281.429),.155)
        slab(s,"brackets",x,4.986,283.487,1.172,.246,4.154)
        slab(s,"brun2",x,5.132,283.477,.095,.122,4.155)
    for h in (281.38,285.643):slab(s,"brun2",0,5.333,h,11.81,.626,.327)
    for j in (-1,1):
        beam(s,"brackets",xr(j*5.136,5.22,276.036),xr(j*5.136,5.22,286.023),.506)
        beam(s,"brun2",xr(j*5.136,5.22,279.106),xr(j*6.08,6.13,285.726),.24)
    # Four meridional iron trusses of the original cupola are now partly
    # covered by modern platforms and transmission hardware.
    for x in (-.648,.648):
        path=[xr(x,5.71*cos(t),285.6+7.615*sin(t)) for t in circle(0,Q,16)]
        stroke(s,"brun2",path,.184)
        inner=[xr(x,4.94*cos(t),285.6+6.844*sin(t)) for t in circle(0,Q,16)]
        stroke(s,"brun1",inner,.157)
        for p,q,a,b in zip(path,path[1:],inner,inner[1:]):
            beam(s,"brun2",p,a,.115)
            beam(s,"angles",p,b,.073)
            beam(s,"angles",q,a,.073)
            beam(s,"brun2",p,p-2*x*X,.127)
    wheel(s,"cupola-ribs",root)

# Assembly: diffusion
def aerial_frame(s,k,x,y,r,z,a):
    ref=Vector(radial(a,r,z,x))
    d=rot(X,a)
    f=rot(F,a)
    beam(s,k,ref-.47*d,ref+.47*d,.041)
    beam(s,k,ref,ref+.36*f,.038)
    for i in (-1,1):
        u=ref+i*.246*d+.317*f
        rod(s,k,u-.342*UP,u+.342*UP,.029,8)
        rod(s,k,u,ref,.024,8)
        for j in (-1,1):
            rod(s,k,u+j*.261*UP,u+j*.261*UP+y*d,.027,7)
def diffusion(root):
    palette()
    paint("beacon","e12d12",.13,.28,light=.35)
    s=skin()
    for z,r in ((282.01,6.387),(285.81,7.056),(288.38,4.841),(292.51,3.205)):
        drum(s,"brun2",r,z-.227,z,72,bevel=.031)
        for dz in (.09,.6,1.146):ring(s,"brun2",r-.066,z+dz,.033,96,7)
        for a in seq(0,tau,round(tau*r/1.017)):
            p=Vector(radial(a,r-.066,z))
            beam(s,"brun1",p,p+1.162*UP,.049)
            beam(s,"brun2",p,Vector(radial(a,r-.942,z-1.237)),.131)
    for a in seq(0,tau,12):
        p=Vector(radial(a,5.978,285.826))
        rod(s,"angles",p,p+UP*2.13,.053)
        rod(s,"zinc",p+UP*2.084,p+UP*3.58,.023)
        for t in (0,.64,1.34):
            rod(s,"brun2",p+t*UP,p+t*UP+Vector(radial(a,-.814,0)),.082)
        for d in (-1,1):
            u=Vector(radial(a,6.686,286.525,d*.246))
            box(s,"brun2",u,(.391,.295,1.389),a,.046)
            box(s,"seam",u+Vector(radial(a,.132,0)),(.325,.107,1.25),a,.041)
    for a in (0,Q,pi,3*Q):
        p=Vector(radial(a,6.20,285.982))
        box(s,"brun2",p-UP*.557,(2.919,1.418,.854),a,.052)
        box(s,"warm-glass",p+Vector(radial(a,.76,-.541)),(2.344,.12,.486),a)
        for x in (-.787,0,.787):
            box(s,"brun2",p+Vector(radial(a,.86,-.541,x)),(.064,.14,.541),a)
        for t in (-1,1):
            u=Vector(radial(a,7.149,285.88,2.212*t))
            rod(s,"angles",u-UP*.165,u+1.407*UP,.095)
            drum(s,"brackets",.217,1.331,1.459,16,u)
            oval(s,"beacon",u+UP*1.586,(.154,.154,.201),14,9)
            dish=Vector(radial(a,6.112,283.775,2.688*t))
            f=rot(F,a)
            rod(s,"angles",dish-.878*f,dish,.128)
            rod(s,"brun2",dish-.213*f,dish+.065*f,.466,24)
            rod(s,"seam",dish+.057*f,dish+.113*f,.438,24)
            rod(s,"brackets",dish+.094*f,dish+.496*f,.042)
    for a in seq(0,tau,24):
        ref=Vector(radial(a,3.10,285.76))
        rod(s,"cable",ref,Vector(radial(a,1.14,297.11)),.044)
    drum(s,"brackets",2.193,285.121,292.553,24)
    finish(s,"radio-galleries",root)
    # Faceted support, two different transmitter arrays, white panels
    # and an open maintenance walkway at the historic 324 m point.
    s=skin()
    for lo,hi,r in ((292.33,299.68,1.61),(299.68,309.83,1.168),(309.83,324.,.651)):
        drum(s,"brun2",r*.751,lo,hi,16)
        count=round((hi-lo)/.869)
        for z in circle(lo,hi,count):
            ring(s,"angles",r,z,.066,24,8)
        for a in seq(0,tau,8):
            f=rot(F,a)
            rod(s,"brun2",r*f+lo*UP,r*f+hi*UP,.062,8)
            for z in seq(lo,hi,count):
                p=r*f+(z-.423)*UP
                q=Vector(radial(a+Q/2,r,z+.423))
                beam(s,"brackets",p,q,.06)
                if hi<321:aerial_frame(s,"zinc",0,.137,r,z,a)
            if hi>321:
                for z in seq(lo+.064,hi-.064,12):
                    box(s,"enamel",r*f+z*UP,(.471,.112,1.109),a,.028)
    for a in seq(0,tau,8):
        f=rot(F,a)
        for j in range(4):
            rod(s,"cable",Vector(radial(a,.885,292.475,j*.061)),Vector(radial(a,.512,323.887,j*.061)),.026)
        p=f*.513+323.81*UP
        beam(s,"brackets",p,f*2.123+323.81*UP,.132)
        beam(s,"brun2",f*1.911+323.81*UP,f*.693+322.857*UP,.077)
        rod(s,"zinc",f*1.914+323.81*UP,f*1.914+324.977*UP,.038)
        if abs(sin(a))<.5:
            beam(s,"brun2",f*1.924+323.81*UP,f*2.278+323.978*UP,.069)
            rod(s,"zinc",f*2.278+323.978*UP,f*2.278+325.071*UP,.04)
    for z in (299.683,309.811,323.812):
        r=1.986 if z<310 else 1.235
        drum(s,"brackets",r,z-.159,z,32,bevel=.027)
        ring(s,"brun1",r-.063,z+.96,.045,40)
        for a in seq(0,tau,12):
            u=Vector(radial(a,r-.063,z))
            rod(s,"brun1",u,u+UP*.976,.034,8)
    for a in (0,Q,pi,3*Q):
        u=Vector(radial(a,1.16,323.436))
        v=Vector(radial(a,2.51,323.075))
        for x in (-.604,.604):
            shift=rot(X,a)*x
            rod(s,"zinc",u+shift,v+shift,.05)
            rod(s,"brun2",u+shift-1.04*UP,v+shift,.047)
        t=rot(X,a)*.709
        for f in seq(0,1,5):rod(s,"brun1",lerp(u,v,f)+t,lerp(u,v,f)-t,.033)
    finish(s,"transmitter",root)
    s=skin()
    # DAB+ radome, 15 March 2022. No item extends above the 330 m tip.
    drum(s,"brun2",.798,324.,324.184,48,bevel=.024)
    for i in range(4):
        z=324.161+1.342*i
        drum(s,"ceramic-white",.401,z,z+1.341,32,bevel=.034)
        drum(s,"seam",.43,z,z+.059,32,bevel=.016)
    drum(s,"enamel",.406,329.52,329.712,32,bevel=.095)
    drum(s,"anodised",.068,329.675,330,16,bevel=.011)
    for a in seq(0,tau,4):
        u=Vector(radial(a,.387,324.216))
        beam(s,"seam",u,u+5.377*UP,.028)
        u=Vector(radial(a,.6,324.189))
        drum(s,"brackets",.041,-.007,.066,6,u)
        v=Vector(radial(a,1.04,324.089))
        rod(s,"zinc",v-UP*.086,v+UP*1.577,.043)
        oval(s,"beacon",v+UP*1.616,(.096,.096,.142),14,9)
    finish(s,"dab-plus",root)
