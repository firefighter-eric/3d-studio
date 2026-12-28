"""Anfiteatro Flavio • Ruin with the eastern part of the arena reinstated.

Local X is the long axis, positive towards Porta Libitinaria, Y points
to the surviving façade. Local z=0 is the piazza outside the steps.
The sector parameter runs counterclockwise from the east, one span per
unit. The outer line is an ellipse divided at equal arc lengths. The
inner line has the same spacing of radial walls, closer at the ends.
The arcades and the hypogeum are modelled as voids, not oblique decals.
"""

finishes.update({
    "tivoli":("e0cdb7",.006,.82),"straw":("e4d5bf",.009,.84),
    "rapolano":("cdbda9",.009,.83),"calx":("fff2d7",.01,.68),
    "rubble":("a88e75",.007,.91),"lava":("746356",.007,.84),
    "sinter":("ad9e88",.01,.85),"pore":("413329",.01,.88),
    "crease":("685447",.03,.91),"tufa":("b18b70",.008,.89),
    "old":("9e6f55",.015,.9),"rose":("c38e70",.008,.86),
    "tile":("cd9a7f",.005,.82),"cocciopesto":("b27960",.008,.8),
    "pozzolana":("926e57",.012,.86),"caementa":("897463",.008,.86),
    "grit":("c2b19d",.015,.82),"gravel":("9c9383",.003,.9),
    "tufo":("bc9b7e",.008,.89),"pietra":("bba691",.005,.83),
    "drab":("b29d86",.01,.82),"cap":("7b756c",.036,.77),
    "iron":("474448",.41,.49),"bar":("38383a",.52,.59),
    "link":("887e72",.32,.58),"russet":("985635",.24,.59),
    "black":("181312",.012,.84),"step":("ede3ce",.008,.77),
    "dust":("d5bf9e",.003,.91),"lichen":("756844",.016,.91),
    "weed":("7b7244",.003,.93),"bed":("665446",.012,.89),
})

# Cosine-series inversion of the elliptic perimeter integral. d is the
# nominal inset in metres. The two ellipses differ by 56 m at both axes.
def curia(k,d,z=0):
    a=k*pi/40
    u=a+.046286*sin(2*a)+.002676*sin(4*a)+.000239*sin(6*a)+.000026*sin(8*a)
    v=u-.145*sin(2*u)-.022*sin(4*u)
    t=d/56
    return (94*(1-t)*cos(u)+38*t*cos(v),78*(1-t)*sin(u)+22*t*sin(v),z)

def pitch(k,d=0):
    x,y,_=curia(k-.5,d)
    u,v,_=curia(k+.5,d)
    return hypot(x-u,y-v)

def bearing(k,d=0):
    x,y,_=curia(k-.02,d)
    u,v,_=curia(k+.02,d)
    return atan2(v-y,u-x)

def bend(s,lo,k,d=0,width=0):
    # Map a local pier/bay from its tangent plane to the ruled bands.
    # Quadratic interpolation across one bay, linear interpolation in depth.
    w=(width or pitch(k,d))*.5
    ox,oy,_=curia(k,0)
    ix,iy,_=curia(k,56)
    x0,y0,_=curia(k-.5,0)
    x1,y1,_=curia(k+.5,0)
    u0,v0,_=curia(k-.5,56)
    u1,v1,_=curia(k+.5,56)
    ax,bx,ay,by=(x1-x0)/2,(x1+x0)/2-ox,(y1-y0)/2,(y1+y0)/2-oy
    au,bu,av,bv=(u1-u0)/2,(u1+u0)/2-ix,(v1-v0)/2,(v1+v0)/2-iy
    v=s["v"]
    for i in range(lo,len(v)):
        x,y,z=v[i]
        t=x/w
        q=(d+y)/56
        v[i]=((1-q)*(ox+t*(ax+t*bx))+q*(ix+t*(au+t*bu)),
              (1-q)*(oy+t*(ay+t*by))+q*(iy+t*(av+t*bv)),z)

def arcband(s,key,a,b,d,e,lo,hi,n=0):
    # Each annular course has its own top, soffit and joints.
    pts=circle(a,b,n or max(2,ceil((b-a)*4)))
    loft(s,key,[[curia(k,y,z) for y,z in ((d,lo),(e,lo),(e,hi),(d,hi))] for k in pts],
         smooth=False,caps=True)

def voussoir(s,key,x,z,ri,ro,y1,y2,a=0,b=pi,n=17):
    loft(s,key,[[(x+r*cos(q),y,z+r*sin(q)) for r,y in ((ri,y1),(ro,y1),(ro,y2),(ri,y2))]
        for q in circle(a,b,n)],smooth=False,caps=True)

def arch(s,key,w,y1,y2,floor,spring,top,r,n=25,x=0):
    # Two abutments and an extruded spandrel with a rounded intrados.
    for i in (-1,1):
        box(s,key,(x+i*(w/2+r)/2,(y1+y2)/2,(floor+top)/2),(w/2-r,y2-y1,top-floor))
    rows=[]
    for a in circle(pi,0,n):
        u=x+r*cos(a)
        zz=spring+r*sin(a)
        rows.append([(u,y1,zz),(u,y2,zz),(u,y2,top),(u,y1,top)])
    loft(s,key,rows,smooth=False,caps=True)

def ash(stream):
    a=sample(stream)
    return "straw" if a<.21 else "tivoli" if a<.65 else "rapolano" if a<.92 else "sinter"

def scars(s,r,x,y,z,a=.13,b=.1):
    # Hammered-out clamp beds with broken, irregular lips and recessed cores.
    angles=[i*tau/7+sample(r,-.25,.25) for i in range(7)]
    uv=[(a*cos(t)*sample(r,.59,1.34),b*sin(t)*sample(r,.62,1.29)) for t in angles]
    rows=[[(x+k*u,y-d,z+k*v) for u,v in uv] for k,d in
          ((1.39,.001),(1,.033),(.68,.012))]
    loft(s,"crease",rows[:2],smooth=False)
    loft(s,"pore",rows[1:]+[[(x+.12*a,y-.006,z-.14*b)]],smooth=False)


# Rolled lips and broken vaults. Corners are independently chipped on
# each run and the aggregate is sampled on the exposed upper face.
def remnant(s,r,k,d,e,z0,z1,z2,width,damage):
    count=21
    lo=len(s["v"])
    rows=[]
    m="pozzolana" if sample(r)<.48 else "old"
    for i in range(count+1):
        t=i/count
        y=t*(e-d)
        z=z1+(z2-z1)*t
        z+=.17*sin(pi*t)+sample(r,-.136,.135)-damage*sin(t*pi)**3
        if i==0: z-=.455
        if i==1: z-=.108
        if i>=count-2: z-=.22*(i-count+3)
        w=width*(.5+sample(r,-.056,.06)-.083*t)
        skew=sample(r,-.141,.142)
        row=[]
        for a,u in ((1,z0),(1,z-.57),(.85,z-.234),(.432,z-.016),(-.15,z),
                    (-.64,z-.097),(-.96,z-.34),(-1,z-.72),(-1,z0)):
            row.append((a*w+skew,y+sample(r,-.081,.08),max(z0+.084,u+sample(r,-.126,.122)) if u!=z0 else u))
        rows.append(row)
        for j in range(2):
            x=skew+sample(r,-.697,.612)*w
            oval(s,"caementa" if i%2 else "rubble",(x,y,z-.058),
                 (sample(r,.103,.218),sample(r,.121,.319),sample(r,.086,.225)),7,4,.173)
    loft(s,m,[line[::-1] for line in rows],smooth=False,caps=True)
    for side in (-1,1):
        for line in range(3):
            path=[]
            for i in range(count+1):
                x,y,z=rows[i][1 if side>0 else -2]
                path.append((x*.968,y,max(z0+.087,z-.36-line*.61)))
            taper(s,"tufo" if line==1 else "caementa",path,.086,.067,5)
    for j in range(28):
        i=int(sample(r,1,count))
        a=rows[i][1 if j%2 else -2]
        if a[2]-z0<.59: continue
        oval(s,"tufo" if j%3 else "caementa",(a[0]*.93,a[1],sample(r,z0+.11,a[2]-.073)),
              (.167,sample(r,.09,.264),sample(r,.061,.153)),7,3,.221)
    bend(s,lo,k,d)

def incline(s,key,k,d,e,top,inner,th,cut=None):
    # Cut through the inclined roof along the walkways and daylight shafts.
    lo=len(s["v"])
    w=pitch(k,d)
    length=e-d
    opening=cut or (0,0,0,0)
    a,b,c,f=opening
    strips=[(-w/2,w/2,0,length)] if not cut else [
        (-w/2,a,0,length),(b,w/2,0,length),(a,b,0,c),(a,b,f,length)]
    for u,v,y1,y2 in strips:
        if min(v-u,y2-y1)<.005: continue
        pts=[]
        for i in range(5):
            x=u+(v-u)*i/4
            line=[]
            for y,q in ((y1,-th),(y2,-th),(y2,0),(y1,0)):
                z=top+(inner-top)*y/length
                line.append((x,y,z+q))
            pts.append(line)
        loft(s,key,pts,smooth=False,caps=True)
    bend(s,lo,k,d)

# Assembly: arcade
def arcade(root):
    r=[279]
    def epigraph(s,number,z):
        pieces=[]
        for qty,letter in ((50,"L"),(40,"XL"),(10,"X"),(9,"IX"),(5,"V"),(4,"IV"),(1,"I")):
            while number>=qty:
                pieces.extend(letter)
                number-=qty
        glyphs={"L":[(-3,4,-3,-4),(-3,-4,3,-4),(3,-4,3,-2)],
                "I":[(0,4,0,-4),(-1,4,1,4),(-1,-4,1,-4)],
                "X":[(-3,4,3,-4),(-3,-4,3,4)],
                "V":[(-3,4,0,-4),(0,-4,3,4)]}
        w=sum(4 if c=="I" else 8 for c in pieces)
        t=-w/2
        u=min(.035,1.22/w)
        for c in pieces:
            dx=2 if c=="I" else 4
            for a,b,m,n in glyphs[c]:
                beam(s,"crease",((t+dx+a)*u,-.256,z+b*.04),
                     ((t+dx+m)*u,-.256,z+n*.04),.033,.014,(0,1,0))
            t+=2*dx

    for j,(low,sill,hi,upto) in enumerate(((.42,.42,10,39),(10,11.78,22.04,38),(22.04,23.82,34.08,37))):
        s=skin()
        for k in range(4,upto+1):
            lo=len(s["v"])
            w=pitch(k)
            edge=w/2
            h=7.05 if j==0 else 6.45
            a=2.31 if not j and k%20==0 else 2.10
            z=sill+h-a
            rwall=2.48-.25*j
            restored=k>=37
            key="tile" if restored else "pietra" if k<5 else "rapolano"
            # The first two bays were stopped up against the Stern spur.
            if k<6:
                box(s,"tufo",(0,1.42,(sill+hi)/2),(a*2+.22,2.23,hi-sill))
            arch(s,key,w+.008,0,rwall,sill,z,hi-1.72,a,36)
            if j:
                rect(s,key,-edge,-.045,low,edge,rwall+.013,sill)
                for i in range(4):
                    box(s,key if restored else ash(r),((i-1.5)*w/4,-.06,sill-.894),
                        (w/4-.012,.29,1.62),bevel=.018)
                rect(s,key,-edge,-.274,sill-.17,edge,rwall+.038,sill)
                for side in (-1,1):
                    if k<5 or sample(r)<.29:
                        scars(s,r,side*sample(r,.7,2.14),-.203,sill-.86,.15,.105)
            # Oversailing stone entablatures. Small dentils beneath upper cornice.
            for i,(z1,z2,dy) in enumerate(((-1.76,-1.36,.5),(-1.36,-1.25,.59),
                  (-1.25,-.67,.474),(-.67,-.54,.59),(-.54,-.43,.71),
                  (-.43,-.29,.89),(-.29,-.112,1.024),(-.112,0,1.082))):
                rect(s,("rose" if restored else "pietra") if i in (0,2,5) else key,
                    -edge,-dy,hi+z1,edge,rwall+.06,hi+z2)
            if j==2:
                for i in range(19):
                    box(s,key,((i-9)*w/19,-.832,hi-.48),(.18,.344,.266))
            # Voussoirs and multiple projecting archivolt mouldings.
            count=21
            for i in range(count):
                t=i*pi/count+.0014
                u=(i+1)*pi/count-.0014
                m=key if restored else ash(r)
                voussoir(s,m,0,z,a-.003,a+.58+sample(r,-.02,.016),-.093,.064,t,u,3)
                if i in (1,4,7,14,17,19) and sample(r)<.39:
                    b=(t+u)/2
                    scars(s,r,(a+.445)*cos(b),-.094,z+(a+.445)*sin(b),.097,.064)
            for dy,ra,rb in ((.163,.015,.112),(.128,.112,.203),(.201,.204,.255)):
                voussoir(s,key,0,z,a+ra,a+rb,-dy,-.052,0,pi,52)
            # Jambs and projecting string course at the springing.
            for side in (-1,1):
                h=z-sill
                for i in range(6):
                    x=(a+edge)*.5*side
                    w0=edge-a
                    m=key if restored else ash(r)
                    dy=sample(r,.084,.127)
                    mid=sill+h*(i+.5)/6
                    box(s,m,(x,-.032,mid),(w0-.004,2*(dy-.032),h/6-.012),bevel=.017)
                    box(s,m,((a+.029)*side,.55,mid),(.072,1.18,h/6-.014))
                    if sample(r)<(.08 if restored else .33):
                        scars(s,r,(a+sample(r,.21,.69))*side,-dy,mid+sample(r,-.18,.18),.082,.083)
                for zz,th,ext in ((-.312,.097,.106),(-.17,.188,.152),(-.047,.094,.243)):
                    box(s,key,((edge+a-ext)*side/2,rwall/2,z+zz),(edge-a+ext,rwall+.51,th))
                for i in range(3):
                    if sample(r)<.7 and k<37:
                        scars(s,r,side*sample(r,a+.65,edge-.15),0,z+sample(r,.6,2.63),.095,.087)
            if j==0 and 6<=k<=36 and k!=20:
                number=k+(19 if k<20 else 18)
                box(s,"rapolano",(0,-.146,z+a+.458),(1.40,.204,.48),bevel=.018)
                epigraph(s,number,z+a+.458)
            bend(s,lo,k)
        finish(s,("porta","portico","loggia")[j],root)

# Assembly: orders
def orders(root):
    # Engaged half shafts with separate torus, scotia, neck, echinus and abacus.
    # Volutes and bent leaf ribs are geometric, including the small returns.
    for j,(floor,sill,h,maxbay) in enumerate(((.42,.42,8.26,39),(10,11.78,20.30,38),
                                          (22.04,23.82,32.34,37),(34.08,36.05,46.04,36))):
        for variant in range(4):
            s=skin()
            r=[41000+variant*79+j]
            m="tile" if variant==3 else ("rapolano","tivoli","straw")[variant]
            shade="tile" if variant==3 else "rapolano"
            b=.585 if j==0 else .557 if j==1 else .504
            if floor<sill:
                box(s,m,(0,-.269,(floor+sill)*.5),(b*2.55,.861,sill-floor),bevel=.032)
                for z,y,d in ((floor+.086,.43,.12),(sill-.15,.511,.21),(sill-.045,.549,.079)):
                    box(s,m,(0,-.22,z),(b*2.69,y*2,d),bevel=.018)
            top=h-(.537,.65,1.04,1.10)[j]
            if j==3:
                box(s,m,(0,-.108,(top+sill)/2),(.977,.5,top-sill),bevel=.019)
                for a,t in ((.08,.16),(.22,.12),(.312,.086)):
                    box(s,m,(0,-.172,sill+a),(1.24-a*.4,.645-a*.6,t),bevel=.017)
            else:
                box(s,m,(0,-.067,sill+.105),(b*2.43,1.438,.21),bevel=.018)
                turn(s,m,[(b*1.11,.19),(b*1.17,.227),(b*1.187,.279),
                     (b*1.16,.32),(b*1.085,.355),(b*1.081,.397),(b*1.05,.417),
                     (b*1.018,.47),(b*1.032,.523),(b*1.09,.544),(b*1.092,.582),
                     (b*1.02,.611),(b,.667)],48,(0,-.068,sill))
                for layer in range(9):
                    z1=sill+.65+layer*(top-sill-.65)/9
                    z2=sill+.65+(layer+1)*(top-sill-.65)/9
                    # The joints follow the taper and a very slight entasis.
                    t1=layer/9
                    t2=(layer+1)/9
                    a=b*(1-.124*t1**1.52)
                    c=b*(1-.124*t2**1.52)
                    turn(s,m if sample(r)<.67 else shade,[(a-.012,z1),(a,z1+.009),
                         (a-.0004,z1+.035),(c+.0004,z2-.035),(c,z2-.01),(c-.012,z2)],48,(0,-.068,0))
                    if sample(r)<.39 and variant!=3:
                        scars(s,r,sample(r,-.133,.133),-.072-(a+c)/2,z2-.049,.083,.056)
                ring(s,m,.904*b,top-.043,.04,48,9,(0,-.068,0))
            if j<2:
                turn(s,m,[(b*.856,top-.072),(b*.911,top+.006),(b*.965,top+.026),
                    (b*.968,top+.084),(b*.998,top+.097),(b*1.009,top+.135),
                    (1.099*b,top+.231),(1.111*b,top+.313),(1.171*b,top+.338),
                    (1.182*b,top+.392),(1.183*b,h)],48,(0,-.068,0))
                if j==1:
                    for side in (-1,1):
                        a=.49*side
                        z=h-.253
                        path=[]
                        for i in range(53):
                            t=i/52
                            q=t*4.47*pi
                            path.append((a+side*(.223-.192*t)*sin(q),-.722,z+(.235-.21*t)*cos(q)))
                        taper(s,m,path,.048,.021,7)
                        oval(s,m,(a,-.608,z),(.234,.105,.226),24,9)
                        oval(s,shade,(a,-.734,z),(.043,.032,.043),10,6)
                    for i in range(7):
                        a=(i-3)*.175
                        oval(s,m,(.614*sin(a),-.066-.608*cos(a),top+.263),(.048,.062,.084),9,6)
            else:
                if j==2:
                    turn(s,shade,[(.44,top-.03),(.44,top+.269),(.494,top+.652),
                         (.532,top+.744),(.637,top+.822),(.595,h)],36,(0,-.063,0))
                else:
                    box(s,m,(0,-.125,top+.41),(1.04,.48,.883))
                for row in range(2):
                    for i in range(-4,5):
                        f=i+.5*row
                        if j==3 and abs(f)>3.25: continue
                        a=f*.382 if j==2 else 0
                        u,v=sin(a),-cos(a)
                        x=.139*f if j==3 else 0
                        y=-.06 if j==2 else .016
                        z=top+.033+row*.29
                        mid=[]
                        for ri,t,w in ((.346,0,.029),(.447,.096,.049),(.487,.222,.074),
                                (.551,.321,.082),(.592,.388,.062),(.64,.367,.046),(.665,.317,.014)):
                            rr=ri-(.105 if j==3 else 0)
                            p=(x+u*rr,y+v*rr,z+t)
                            mid.append([(p[0]+du*(-v)+u*dv,p[1]+du*u+v*dv,p[2]-abs(du)*.33)
                                for du,dv in ((w,0),(w*.55,.041),(0,.022),(-w*.55,.041),(-w,0),(0,-.05))])
                        loft(s,m,mid,smooth=True,caps=True)
                        taper(s,m,[line[2] for line in mid],.017,.011,5)
                for side in (-1,1):
                    arr=[]
                    for i in range(32):
                        t=i/31
                        q=t*3.37*pi
                        arr.append((side*(.525+(.14-.129*t)*sin(q)),-.528,
                                   h-.241+(.137-.121*t)*cos(q)))
                    taper(s,m,arr,.048,.024,7)
                    oval(s,m,(side*.517,-.427,h-.253),(.151,.099,.16),12,8)
                box(s,m,(0,-.042,h-.157),(1.302,1.29,.117),bevel=.032)
                oval(s,m,(0,-.662,h-.179),(.112,.084,.125),13,7)
            box(s,m,(0,-.049,h-.062),(1.435,1.42,.145),bevel=.027)
            src=None
            for k in range(3,maxbay+1):
                variant_id=(k*11+k//7+j)%3 if k<37 or j>=2 else 3
                if variant!=variant_id: continue
                xyz=curia(k+.5,0)
                az=bearing(k+.5)
                if src:
                    repeat(src,root,xyz,az)
                else:
                    src=finish(s,("tuscan","ionic","corinthian","lesene")[j],root,xyz,az)

# Assembly: velarium
def velarium(root):
    r=[62]
    s=skin()
    for k in range(4,37):
        lo=len(s["v"])
        w=pitch(k)
        edge=w/2
        window=k%2==1 and 7<=k<=35
        y=1.52
        crown=48.50
        if k in (8,17,27,28,30): crown-=sample(r,.84,1.35)
        elif k in (3,10,15,26,30,31,32,37): crown-=sample(r,.052,.28)
        def row(h0,h1,a,b,maxw):
            n=max(1,round((b-a)/maxw))
            pts=[a]+[a+(b-a)*(j+sample(r,-.24,.24))/n for j in range(1,n)]+[b]
            for j in range(n):
                dx=sample(r,.054,.115)
                m=ash(r)
                rect(s,m,pts[j]+.006,-dx,h0+.009,pts[j+1]-.006,.096,h1-.011)
                if sample(r)<.132:
                    x=sample(r,pts[j]+.13,pts[j+1]-.13)
                    scars(s,r,x,-dx-.001,sample(r,h0+.18,h1-.19),.076,.081)
        # Recessed base apertures are independent of the alternating high windows.
        vent=k%2==0 and k not in (2,4,18,22)
        for z0,z1,m in ((34.08,34.64,0),(34.64,35.49,.65 if vent else 0),
                         (35.49,36.05,0),(36.05,39.44,0),(39.44,42.28,1.03 if window else 0),
                         (42.28,45.95,0),(45.95,crown,0)):
            ranges=[(-edge,-m),(m,edge)] if m else [(-edge,edge)]
            for a,b in ranges:
                rect(s,"drab",a,0,z0,b,y,z1)
                if z0>=45.95: continue
                n=max(1,round((z1-z0)/.741))
                for i in range(n):
                    row(z0+(z1-z0)*i/n,z0+(z1-z0)*(i+1)/n,a,b,1.43)
                rect(s,("old" if k<12 or k>31 else "tufo"),a,y-.068,z0,b,y+.093,z1)
                if sample(r)<.65:
                    for _ in range(3):
                        x=sample(r,a+.24,b-.24)
                        rect(s,"pore",x-.082,y+.086,(z1+z0)/2-.084,x+.082,y+.105,(z1+z0)/2+.084)
        rect(s,"pietra",-edge,-.173,35.93,edge,.017,36.09)
        if window:
            rect(s,"rapolano",-1.25,-.169,39.26,1.25,.158,39.44)
            rect(s,"straw",-1.31,-.162,42.28,1.31,.161,42.55)
            for side in (-1,1):
                box(s,"straw",(side*1.16,-.067,40.86),(.263,.207,2.84))
            for j in range(1,6):
                rod(s,"iron",(-1.03+j*2.06/6,.488,39.43),(-1.03+j*2.06/6,.488,42.28),.021,6)
            for j in range(1,5):
                rod(s,"iron",(-1.033,.50,39.44+j*.568),(1.033,.50,39.44+j*.568),.021,6)
        # Channels pass all the way through the forward projection of the cornice.
        if crown>47.78:
            for a,b in ((46.02,46.33),(46.33,46.94),(46.94,47.18)):
                q=.5 if a<46.4 else .597
                rect(s,"pietra",-edge,-q,a,edge,y+.02,b)
            ext=1.362
            for j in range(3):
                x=(j-1)*w/3
                a,b=x-w/6,x+w/6
                for u,v in ((a,x-.203),(x+.203,b)):
                    rect(s,ash(r),u,-ext,47.18,v,y+.026,crown)
                rect(s,"sinter",x-.203,-ext,47.18,x+.203,-1.114,crown)
                rect(s,"sinter",x-.203,-.725,47.18,x+.203,.067,crown)
                rect(s,"pietra",a,-1.437,crown-.31,b,-1.27,crown-.143)
                rect(s,"straw",a,-1.51,crown-.148,b,-1.326,crown)
                for i in range(5):
                    box(s,"rapolano",(x+(i-2)*w/15,-.856,47.066),(.266,.803,.324))
            for j in range(10):
                x=(j-4.5)*w/10
                box(s,"sinter",(x,-.563,46.214),(.38,.278,.33))
        else:
            for j in range(5):
                x=(j-2)*w/5
                t=sample(r,.02,.18)
                box(s,ash(r),(x,.685,crown-t/2+.002),(w/5-.03,1.795,t))
        for i in (-1,0,1):
            x=i*w/3
            if k==4 or (k,i) in ((5,-1),(8,0),(17,1),(26,1),(33,0)): continue
            rect(s,"sinter",x-.357,-.481,41.952,x+.357,.011,42.87)
            slot=[(-.728,.611,42.204),(-.943,.752,42.481),(-1.287,.856,42.65),
                  (-1.308,.849,42.95)]
            loft(s,ash(r),[[(x+a*ww/2,b,z) for a,b in ((-1,q),(1,q),(1,.128),(-1,.128))]
                  for q,ww,z in slot],smooth=False,caps=True)
            rect(s,"pore",x-.19,-1.098,42.949,x+.19,-.741,42.958)
        bend(s,lo,k)
    finish(s,"velarium",root)

# Assembly: ambulatories
def ambulatories(root):
    r=[214]
    s=skin()
    # Second ring of piers, including the triumphal passage behind Valadier.
    for k in range(3,42):
        lo=len(s["v"])
        d=7.33
        w=pitch(k,d)
        e=w/2
        key="rose" if k>39 or k<5 else "pietra"
        for i,(z,h,t) in enumerate(((.42,5.46,10.71),(10.71,16.21,22.28),(22.28,28.22,32.24))):
            if i==2 and not (k in range(12,27) or k in range(5,10)): continue
            if i==1 and (k<4 or k>40): continue
            radius=2.215 if k==40 else 1.957
            arch(s,key,w+.002,0,2.02,z,h,t,radius,27)
            for j in (-1,1):
                for height,sec,dx in ((h-.3,.24,.085),(h-.115,.15,.162),(h-.023,.083,.217)):
                    box(s,"rapolano",(j*(e+radius-dx)*.5,1.01,height),(e-radius+dx,2.46,sec))
                for ii in range(7):
                    za=z+(h-z)*ii/7
                    zb=za+(h-z)/7
                    dy=sample(r,.052,.097)
                    box(s,ash(r),(j*(e+radius)*.5,-.012,(za+zb)*.5),(e-radius-.007,2*(dy-.012),zb-za-.009))
                    if sample(r)<.31:
                        scars(s,r,j*(e+radius)/2,-dy,(za+zb)*.5,.12,.081)
            if k>=39 or k<=4:
                voussoir(s,"straw",0,h,radius,radius+.34,-.136,.013,0,pi,36)
                for hh,th,ext in ((t-.49,.45,.14),(t-.17,.24,.31),(t+.013,.116,.366)):
                    box(s,"straw",(0,.84,hh),(w,1.98+ext,th))
                if k==40 and not i:
                    box(s,"straw",(0,-.257,9.525),(3.719,.388,2.686),bevel=.034)
                    box(s,"sinter",(0,-.459,9.525),(3.35,.028,2.39))
                    box(s,"tivoli",(0,-.477,9.525),(3.243,.028,2.276))
                    for line in range(8):
                        box(s,"sinter",(0,-.5,10.447-line*.242),(2.8-abs(line-4)*.227,.02,.06))
        bend(s,lo,k,d)
    finish(s,"ambulacrum",root)

    s=skin()
    # Raised paving stands on barrel vaults through which the radial routes cross.
    for i,(k1,k2,z0,z1) in enumerate(((4,39,5.31,10.72),(4,38,16.12,22.28),(12,26,28.23,33.58))):
        for k in range(k1,k2+1):
            for l in range(2):
                if i==2 and l: continue
                lo=len(s["v"])
                d=(2.35-.25*i if not l else 9.25)
                width=pitch(k,d)
                length=(7.39 if not l else 14.55)-d
                cap=2.11 if i==2 else 2.48
                # Approximate the intersections by two orthogonal vaults.
                rows=[]
                nx=24
                for ix in range(nx+1):
                    x=(ix/nx-.5)*width
                    row=[]
                    for iy in range(15):
                        t=(iy/14-.5)*2
                        z=z0+cap*sqrt(max(0,1-min(t*t,(x/1.996)**2)))
                        row.append((x,iy*length/14,z))
                    row.extend([(x,length,z1-.10),(x,0,z1-.10)])
                    rows.append(row)
                loft(s,"tufo" if not i else "pozzolana",rows,smooth=False,caps=True)
                rect(s,"pietra",-width*.5,-.031,z1-.132,width*.5,length+.031,z1)
                bend(s,lo,k,d)
        # Short transverse ribs at support lines and at the two exposed ends.
        for k in range(k1-1,k2+1):
            for l in range(2):
                if i==2 and l: continue
                lo=len(s["v"])
                d=2.35-.25*i if not l else 9.25
                length=(7.39 if not l else 14.55)-d
                for j in range(17):
                    a=pi*j/17+.0008
                    b=a+pi/17-.0016
                    voussoir(s,ash(r),0,z0,length/2-.17,length/2+.174,-.415,.415,a,b,3)
                if k==k2 or k==k1-1:
                    arch(s,"tile" if k>37 or k<4 else "tufo",length+.332,-.48,.48,
                         z0-5,z0,z1-.007,length/2-.165,31)
                    rect(s,"rapolano",-length*.5-.17,-.656,z1-.493,length*.5+.17,.656,z1+.126)
                for t in range(lo,len(s["v"])):
                    x,y,z=s["v"][t]
                    s["v"][t]=(-y,x+length/2,z)
                bend(s,lo,k+.5,d)
    finish(s,"vaults",root)

    s=skin()
    for k in range(3,42):
        lo=len(s["v"])
        d=9.22
        w=pitch(k,d)
        if k not in range(4,40):
            # Exposed eastern and western extensions.
            rect(s,"drab",-w*.5,-1.92,9.155,w*.5,5.14,10.68)
            if k!=3:
                rect(s,"pietra",-w*.5,-1.89,10.68,w*.5,5.14,11.65)
            if k==40:
                rect(s,"tufo",-w*.5,-1.926,21.903,w*.5,5.14,23.61)
                q=len(s["v"])
                arch(s,"rose",5.54,-.728,.728,11.51,16.851,22.1,1.949,29)
                for t in range(q,len(s["v"])):
                    x,y,z=s["v"][t]
                    s["v"][t]=(-y+.42*w,x+2.471,z)
            if k in (3,41):
                start=len(s["v"])
                arch(s,"rose",5.45,-.65,.65,.42,5.227,10.613,2.18,33)
                for t in range(start,len(s["v"])):
                    x,y,z=s["v"][t]
                    s["v"][t]=(-y+(-1 if k==3 else 1)*w*.345,x+2.576,z)
                box(s,"pietra",(0,.882,11.17),(w,5.45,1.008))
        if k in range(12,27):
            rect(s,"tile",-w*.5,0,31.76,w*.5,5.16,32.84)
        bend(s,lo,k,d)
    finish(s,"passage",root)

# Assembly: spurs
def spurs(root):
    # Stern closed two damaged arcades behind a continuous triangular buttress.
    s=skin()
    origin_bay=3.5
    def slope(z):
        return -12.59+(z-.42)*.232
    for z0,z1 in ((.42,1.75),(1.75,21.56),(21.56,21.87),(21.87,46.65)):
        ext=.077 if z1==21.87 or z1==1.75 else 0
        loft(s,"rose" if ext else "tile",[
            [(x,y,z) for x,y in ((slope(z)-ext,-.112-ext),(.16,-.112-ext),
             (.16,3.43+ext),(slope(z)-ext,3.43+ext))] for z in (z0,z1)],smooth=False,caps=True)
    loft(s,"tile",[[(-2.035,-.075,46.64),(.13,-.075,46.64),(.13,3.38,46.64),(-2.035,3.38,46.64)],
         [(-.676,-.063,47.916),(.13,-.063,47.916),(.13,2.031,47.916),(-.676,2.031,47.916)]],smooth=False,caps=True)
    # The narrow table is bedded into the face towards the piazza.
    box(s,"rapolano",(-6.282,-.165,8.22),(3.518,.219,1.856),bevel=.063)
    box(s,"calx",(-6.282,-.246,8.22),(3.24,.103,1.54),bevel=.031)
    for size,z in ((2.55,8.57),(2.17,8.19),(1.514,7.843)):
        for j in range(17):
            if j in (6,11):continue
            box(s,"sinter",(-6.282+(j-8)*size/17,-.301,z),(size/28,.012,.167))
    # The interior skin continues to the second arcade.
    for j,(z,h) in enumerate(((.42,10),(10,22.04),(22.04,28.775))):
        lo=len(s["v"])
        for i in range(2):
            a=4.48+i*4.23
            arch(s,"rose",4.567,-.59,.74,z,z+(3.31 if j!=2 else 2.4),h,
                 1.137 if i==0 else 1.29,21)
            for l in range(lo,len(s["v"])):
                x,y,t=s["v"][l]
                s["v"][l]=(-y,a+x,t)
            lo=len(s["v"])
    # The roof plunges behind the high skin, visible from the arena.
    for j in range(19):
        y=2.67+.42*j
        box(s,"rose",(.025,y,28.3+(8.8-j*.441)/2),(1.31,.432,8.8-j*.441+.178))
    bend(s,0,origin_bay)
    finish(s,"stern",root)
    s=skin()
    # At the western end Valadier rebuilt an extra bay at each descent.
    for i,(k,z0,z1) in enumerate(((39.5,.42,10),(38.5,10,22.04),(37.5,22.04,34.08),
                                  (36.5,34.08,47.25))):
        lo=len(s["v"])
        depth=7.85 if i<2 else 6.23
        a=3.9 if i<2 else 2.78
        loft(s,"tile",[[(-.35,1.24,z),(t,1.24,z),(t,depth,z),(-.35,depth,z)]
             for t,z in ((a,z0),(.713,z1))],smooth=False,caps=True)
        if i<3:
            rect(s,"rose",-.575,-.39,z1,.562,depth,z1+1.51)
            rect(s,"pietra",-.651,-.554,z1+1.42,.661,depth,z1+1.626)
            rect(s,"rose",-6.78,-.064,z1,-.559,1.94,z1+1.436)
            rect(s,"pietra",-6.82,-.11,z1+1.436,-.55,1.96,z1+1.589)
        if i==0:
            box(s,"step",(.563,.674,7.83),(1.83,.129,.686),bevel=.023)
        bend(s,lo,k)
    finish(s,"valadier",root)

# Assembly: substructures
def substructures(root):
    # Radial access walls under the visitor terraces. The main portals
    # continue through both galleries without crossing a wall.
    r=[37001]
    s=skin()
    for k in range(80):
        d=16.39
        lo=len(s["v"])
        w=pitch(k,d)
        m=1.277 if k%4 else 1.36
        for side in (-1,1):
            x=(w*.5-m*.25)*side
            box(s,"old" if k%6 else "rubble",(x,6.23,5.56),(m*.5,12.56,10.32))
            for j in range(7):
                box(s,"pietra",(x,12.331,1.021+j*1.379),(m*.5+.031,.882,1.37))
        # Inclined stairs to the first vomitoria, staggered with open tunnel bays.
        if k%4 in (2,3) and k not in (19,39,59,79):
            for i in range(30):
                box(s,"tufo" if i%5 else "sinter",(0,.286+i*.387,.506+i*.245),
                     (w-m+.041,.418,.258))
                if i%4==1:
                    box(s,"pozzolana",(0,.29+i*.387,.46+i*.245/2),(w-m-.13,.468,.236+i*.245))
            box(s,"rubble",(0,5.962,3.597),(w-m,13.58,.495),tilt=.555)
        rad=(w-m)/2
        arch(s,"pozzolana",w,.013,12.71,.42,7.15,10.68,rad,26)
        rect(s,"grit",-w*.5,-.031,10.641,w*.5,14.932,10.968)
        # Perimeter arcade behind the lower flights with a second, higher
        # lintel at each principal gate.
        bend(s,lo,k,d)
    finish(s,"substructure",root)

    s=skin()
    for k in range(80):
        d=30.501
        w=pitch(k,d)
        e=w/2
        lo=len(s["v"])
        m="rose" if k%5 else "tufo"
        direct=k%20==0
        tall=direct or k%4==3
        high=9.42 if direct else 8.033 if tall else 6.368
        a=(.407 if direct else .324 if tall else .302)*w
        arch(s,m,w+.002,-.032,1.76,.42,high-a,10.77,a,27)
        voussoir(s,"cocciopesto",0,high-a,a,a+.232,1.72,1.866,0,pi,24)
        if k in (2,3,37,38,42,43,47,49,50,70,77):
            rect(s,"cedar",-a,.823,.42,a*.988,.977,high-a)
            for j in (-1,1):
                box(s,"russet",(j*.496*a,.971,(high-a+.42)/2),(.918*a,.151,high-a-.64))
                for i in range(6):
                    box(s,"bar",((i-2.5)*a*.147+j*.492*a,1.069,high-a-1),(.048,.036,1.539))
            rect(s,"iron",-a,1.08,high-a-1.82,a,1.151,high-a-1.74)
            rect(s,"iron",-a,1.071,high-a-.234,a,1.133,high-a-.124)
        if high<=6.5:
            # Clerestory slit at the compact passages.
            a0=.658
            # Opening recessed into the drum below the continuous balustrade.
            box(s,"black",(0,1.768,9.112),(1.25,.022,1.292))
            for side in (-1,1):
                box(s,"pietra",(side*a0,1.792,9.112),(.134,.269,1.48))
                box(s,"pietra",(0,1.792,9.112+side*.70),(1.494,.282,.117))
        if direct:
            for side in (-1,1):
                x=side*e
                box(s,"pietra",(x,2.049,6.167),(.929,1.381,11.502))
                for z in (1.54,4.361,7.11,9.284,11.31):
                    box(s,"straw",(x,2.042,z),(1.17,1.595,.232),bevel=.038)
                for i in range(11):
                    box(s,"rapolano",(x,2.588,i*.92+1.385),(.944,.34,.897))
            rect(s,"pietra",-e-.6,1.752,10.611,e+.6,2.689,11.66)
            voussoir(s,"tivoli",0,9.42-a,a,a+.283,1.769,2.553,0,pi,28)
        rect(s,"tufo",-e,-.087,10.73,e,1.804,11.15)
        if not direct:
            rect(s,"cocciopesto",-e,.421,11.03,e,1.766,12.673)
            rect(s,"drab",-e,.366,12.671,e,1.819,12.803)
            for j in range(9):
                x=sample(r,-e+.096,e-.096)
                q=sample(r,11.21,12.609)
                rect(s,"pozzolana",x-.136,1.736,q-.056,x+.136,1.784,q+.047)
        else:
            for j in range(6):
                box(s,"pietra",(0,1.69-.367*j,11.28-.105*j),(w-.726,.392,.154))
        bend(s,lo,k,d)
    finish(s,"vomitoria",root)

# Assembly: inner_ambulatory
def inner_ambulatory(root):
    # The third perimeter wall is the envelope on the side facing the Caelian.
    # Socket scars are placed per course, never as a repeating façade texture.
    r=[1277]
    for level in range(2):
        s=skin()
        for k in range(80):
            lo=len(s["v"])
            d=14.44
            w=pitch(k,d)
            edge=w/2
            axis=k%20==0
            outer=k>=41 or k<4
            if level==0:
                floor,h,t= .42,5.584,10.78
            else:
                floor,h,t=10.78,17.256,19.882
            a=w*.298 if not axis else 2.069
            if k in (2,3,42,43,52,68,73,76) and level:
                a-=.23
            key="pietra" if outer else ("old" if level else "tufo")
            arch(s,key,w+.003,0,2.061,floor,h,t,a,36)
            if k in (0,40) and level:
                # Filled niche with stepped stone commemorative tablet.
                rect(s,"drab",-a,.336,floor,a,1,t-1.2)
                rect(s,"straw",-1.21,.056,10.32,1.21,.46,14.71)
                rect(s,"calx",-1.04,-.083,10.548,1.04,.136,14.551)
                rect(s,"straw",-.73,.127,14.71,.73,.457,15.96)
                voussoir(s,"straw",0,15.96,.007,.73,.127,.457,0,pi,25)
                for j in range(12):
                    box(s,"sinter",(0,-.084,10.93+j*.294),(1.5 if j%4 else .929,.019,.069))
            if level and k not in (18,20,27,37,53,59,60,75,76):
                ht=sample(r,11.88,12.54)
                rect(s,"caementa",-a-.062,-.021,10.78,a+.061,1.86,ht)
                if k%7:
                    for j in range(3):
                        box(s,"tufo",((j-1)*a*.637,.13,ht),(a*.62,.399,.147))
            if outer:
                for side in (-1,1):
                    for i in range(7):
                        z0=floor+(h-floor)*i/7
                        z1=z0+(h-floor)/7
                        q=sample(r,.121,.238)
                        box(s,ash(r),(side*(edge+a)*.5,-q*.44,(z0+z1)/2),
                            (edge-a-.013,1.12*q,z1-z0-.014),bevel=.027)
                        rect(s,"sinter",side*a-.048,.022,z0+.009,side*a+.048,1.381,z1-.018)
                        if sample(r)<.65:
                            scars(s,r,side*(a+sample(r,.12,edge-a-.114)),-q,z1-.158,
                                  sample(r,.069,.156),sample(r,.054,.128))
                        if sample(r)<.18:
                            scars(s,r,side*(a+.154),-q,z1-.47,.095,.064)
                    for z,ext,hh in ((h-.484,.16,.126),(h-.351,.2,.17),(h-.224,.228,.098),
                                     (h-.096,.283,.165),(h-.012,.318,.064)):
                        box(s,"tivoli" if sample(r)<.8 else "pietra",
                              (side*(a+edge-ext)/2,.858,z),(edge-a+ext,2.171+ext,hh))
                for i in range(19):
                    t0=pi*i/19+.0023
                    t1=pi*(i+1)/19-.0023
                    y=-sample(r,.121,.186)
                    voussoir(s,ash(r),0,h,a-.007,a+.432,y,.044,t0,t1,3)
                    if sample(r)<.267:
                        mid=(t0+t1)/2
                        scars(s,r,(a+.22)*cos(mid),y,h+(a+.22)*sin(mid),.091,.067)
                for side in (-1,1):
                    for j in range(3):
                        cx=side*(edge-.436)
                        z=h+.315+.719*j
                        m=ash(r)
                        rect(s,m,cx-.375,-.106,z-.343,cx+.391,.17,z+.348)
                        if sample(r)<.54: scars(s,r,cx,-.109,z,.124,.109)
                if not level:
                    # Chipped travertine across the seat of the lost arcade.
                    for j in range(6):
                        x=-edge+w*(j+.5)/6
                        height=sample(r,.656,.898)
                        box(s,ash(r),(x,.165,8.756),(w/6-.016,.734,height),bevel=.087)
                        scars(s,r,x+sample(r,-.232,.234),-.208,8.55,.15,.095)
                        box(s,"caementa" if k%5 else "tufo",(x,.233,9.906),
                            (w/6+.004,sample(r,.86,1.064),1.802))
                    for i in range(19):
                        x=sample(r,-edge+.26,edge-.26)
                        oval(s,"rubble" if i%2 else "caementa",(x,-.212,sample(r,9.34,10.578)),
                             (sample(r,.13,.33),sample(r,.057,.186),sample(r,.08,.29)),7,4,.293)
                if axis or k in (1,39,41,42,43):
                    for j in (-1,1):
                        box(s,"tivoli",(j*(a+edge)*.5,-.182,(floor+h)/2),(.657,.91,h-floor-.06))
                        for z in (floor+.18,h-.39):
                            box(s,"straw",(j*(a+edge)*.5,-.223,z),(.85,1.124,.28),bevel=.042)
            else:
                voussoir(s,"pozzolana",0,h,a,a+.32,-.108,.044,0,pi,26)
                for side in (-1,1):
                    box(s,"sinter",(side*(a+edge-.125)/2,.887,h-.096),(edge-a+.125,2.53,.22))
            bend(s,lo,k,d)
        finish(s,"ruined-portico" if level else "ruined-gates",root)

    s=skin()
    for k in range(80):
        lo=len(s["v"])
        d=14.44
        w=pitch(k,d)
        edge=w/2
        # Spandrels over the second level have intermittent secondary arches.
        holes=(k in (0,40,42,45,48,51,54,61,65,70,74,78) or
               k<39 and k not in (1,2,6,12,18,20,24,27,31,36,37))
        if holes:
            rad=min(1.69,w*.287)
            arch(s,"tufo",w+.003,.017,2.079,19.882,21.775,24.298,rad,29)
            voussoir(s,"pietra",0,21.775,rad,rad+.335,-.106,.076,0,pi,31)
            for side in (-1,1):
                rect(s,"sinter",side*(rad+.16)-.17,-.124,19.868,side*(rad+.16)+.14,.078,21.764)
        else:
            rect(s,"rubble",-edge,0,19.882,edge,2.08,24.298)
            if k>=40:
                for j in range(5):
                    for i in range(4):
                        x=(i-1.5)*w/4
                        y=sample(r,.053,.182)
                        z=20.323+j*.879
                        box(s,"rapolano" if j<2 else "rubble",(x,.013-y*.5,z),
                           (w/4-.014,y+.026,.859))
                        if sample(r)<.207: scars(s,r,x,-y,z,.123,.078)
        if k>=40:
            for side in (-1,1):
                for i in range(5):
                    box(s,ash(r),((edge-.359)*side,-.06,20.32+.877*i),
                          (.712,sample(r,.31,.654),.867),bevel=.026)
            if k in range(53,61):
                rect(s,"sinter",-edge,-.275,22.734,edge,.119,22.932)
                rect(s,"tivoli",-edge,-.345,22.935,edge,.196,23.144)
        rect(s,"pietra",-edge,-.064,24.298,edge,2.106,24.574)
        if k in (0,1,38,39,40,41,42,52,53,54,55,56,57,58,59,60,69,70,71,72,79):
            # The broken crown has an irregular rubble edge before each step.
            h=24.77 if k in (52,53,54,55,56,57,58,59,60,69,70,71,72) else 25.47
            for j in range(14):
                x=(j-6.5)*w/14
                t=sample(r,h-.19,h+.267)
                if k in (42,60,72): t+=2.24*(j/14)**4
                if k in (38,52,69,79): t+=2.24*(1-j/14)**4
                box(s,"tufo",(x,1.03,(24.55+t)/2),(w/14+.009,1.95,t-24.55))
                for _ in range(3):
                    oval(s,"tufo" if j%2 else "pozzolana",(x,sample(r,.226,1.852),t),
                         (.255,.31,sample(r,.047,.196)),7,4,.191)
        else:
            h=30.654+sample(r,-.23,.139)
            a=.824 if k<=39 else .936
            window=k<38 or k in (43,45,46,47,48,49,50,51,61,63,65,67,73,74,75,77,78)
            coords=[(-edge,edge)] if not window else [(-edge,-a),(a,edge)]
            t0=25.677
            t1=28.798+sample(r,-.493,.349)
            key="old" if k%4 else "cocciopesto"
            for a0,a1 in coords:
                rect(s,key,a0,.172,24.574,a1,1.763,h)
                for i in range(4):
                    scars(s,r,sample(r,a0+.211,a1-.22),.168,sample(r,25.12,h-.13),.069,.086)
            for sign in (-1,1):
                box(s,"pozzolana",(sign*(edge-.092),.187,(24.56+h)/2),(.221,.238,h-24.56))
            if window:
                rect(s,key,-a,.171,24.574,a,1.762,t0)
                rect(s,key,-a,.171,t1,a,1.762,h)
                rect(s,"pozzolana",-a,.036,t1,a,1.784,t1+.16)
                # Flat radial brick lintel.
                for i in range(17):
                    u=(i-8)/8
                    x=u*a
                    box(s,"rose" if i%3 else "tile",(x,.092,t1+.297-.11*u*u),
                        (a/8-.015,.191,.446-.236*u*u))
            rect(s,"pozzolana",-edge,.124,h-.094,edge,1.825,h+.061)
        bend(s,lo,k,d)
    finish(s,"brick-crown",root)

# Assembly: summa
def summa(root):
    r=[733]
    s=skin()
    # The two principal cross-passages are interrupted by high doorways
    # rather than duplicated inclined walls across the axis.
    for k in range(80):
        if k in (79,39,0,40): continue
        d=16.31
        end=sample(r,25.74,27.66)
        if k in (3,11,18,26,35,44,52,61,70): end-=sample(r,1.91,4.29)
        if k in (5,22,31,42,51,68,76): end-=5.7
        h=sample(r,22.46,24.59)
        cut=sample(r,.026,.84)
        if k in (7,12,29,43,50,55,58,64,67,73,75,77):
            h-=sample(r,1.41,4.19)
            cut=sample(r,1.35,3.39)
        z2=max(12.716,24.1-(end-16.31)*1.131)
        remnant(s,r,k+.5,d,end,10.86,h,z2,1.511,cut)
    finish(s,"summa-ribs",root)
    s=skin()
    for k in range(80):
        d=16.425
        w=pitch(k,d)
        lo=len(s["v"])
        # Inward-facing arches above the exposed terrace.
        t=24.556
        rad=1.668
        if k in (0,40):
            arch(s,"rubble",w+.09,0,9.722,10.84,17.519,t,2.189,34)
            voussoir(s,"caementa",0,17.519,2.189,2.528,9.66,9.951,0,pi,27)
        elif k in (1,39,41,79,42,78,4,18,19,36,38):
            length=9.702 if k in (1,39,41,79) else sample(r,5.43,8.26)
            rad=sample(r,1.352,1.802)
            arch(s,"caementa",w,-.158,length,10.854,13.31,16.86,rad,24)
            loft(s,"rubble",[[(-w/2,0,16.846),(w/2,0,16.846),
                               (w/2,length,16.846),(-w/2,length,16.846)],
                              [(-w/2,0,t),(w/2,0,t),(w/2,length,17.192),(-w/2,length,17.192)]],
                              smooth=False,caps=True)
            voussoir(s,"tufo",0,13.31,rad,rad+.26,length-.063,length+.14,0,pi,26)
        elif k not in range(53,60) and k%5!=3:
            dy=sample(r,1.016,2.76)
            arch(s,"pozzolana",w,-.08,dy,10.865,19.968,23.97,1.877,26)
            voussoir(s,"old",0,19.968,1.877,2.245,dy-.036,dy+.083,0,pi,27)
            for side in (-1,1):
                box(s,"tufo",((w*.5+1.877)*side*.5,dy*.79,19.901),((w*.5-1.677),dy*.633,.268))
        else:
            for sign in (-1,1):
                if sample(r)>.22:
                    a,b=(0,sample(r,.45,1.65)) if sign>0 else (pi-sample(r,.45,1.6),pi)
                    voussoir(s,"rubble",0,19.134,1.75,2.67,-.088,.876,a,b,14)
        bend(s,lo,k,d)
        if k in range(13,28) and k!=20:
            # Remnant of the smooth backing left under the vanished upper seats.
            gap=(-.893,.893,6.52,9.032) if k in (16,19,23,26) else None
            if k==23: gap=(-1.27,1.41,1.2,6.618)
            incline(s,"caementa" if k%5 else "rubble",k,d,27.63,24.572,15.252,1.094,gap)
            q=len(s["v"])
            width=pitch(k,26.32)
            arch(s,"old",width,0,1.31,10.86,13.055,15.24,min(1.55,width*.349),23)
            bend(s,q,k,26.32)
        if k in (2,3,10,11,32,33,48,62):
            incline(s,"rubble",k,d,26.72,23.816,12.837,.86)
    finish(s,"summa",root)

# Assembly: ima
def ima(root):
    r=[2067]
    s=skin()
    # Lower arcades. The strip on the north retains the backing of the seats.
    for k in range(80):
        if k%20 in (0,19) or k in (1,2,3,4,5,6,7):continue
        d=sample(r,33.572,35.641)
        end=sample(r,43.615,44.642)
        z=sample(r,9.905,11.194)
        if k%8==4: d+=2.036
        if k in (32,34,35,42,45,51,54,66,70,74):
            end-=sample(r,.61,2.5)
            d+=.703
            z-=sample(r,.93,3.152)
        remnant(s,r,k+.5,d,end,.485,z,6.419,1.213,sample(r,.089,.696))
    finish(s,"ima-ribs",root)
    s=skin()
    for k in range(80):
        if not k%20 or k in (1,2,3,4,5,6,7): continue
        lo=len(s["v"])
        d=43.536
        w=pitch(k,d)
        e=w/2
        ht=6.621+sample(r,-.27,.31)
        if k in (11,12,34,35,38,41,42,43,52,57,58,59,70,76,77,79):
            # Apertures where the keystone has fallen.
            for side in (-1,1):
                h=sample(r,3.63,6.028)
                box(s,"rubble",(side*(e-.243),.547,(h+.42)/2),(.484,1.236,h-.42))
                for i in range(5):
                    oval(s,"caementa",(side*(e-.23),sample(r,.17,.938),h),
                          (.247,.391,.146),7,4,.21)
        else:
            key="tufo" if k%3 else "tufa"
            spring=sample(r,4.456,4.849)
            radius=min(1.168,w*.313)
            arch(s,key,w,-.021,1.294,.42,spring,ht,radius,22)
            voussoir(s,"old",0,spring,radius,radius+.23,1.261,1.328,0,pi,24)
            for side in (-1,1):
                box(s,"pozzolana",(side*(radius+e-.143)/2,.654,spring-.089),(e-radius+.143,1.543,.204))
            for i in range(8):
                x=(i-3.5)*w/8
                high=sample(r,.016,.274)
                box(s,"caementa",(x,.617,ht+high/2-.025),(w/8+.009,1.311,high+.04))
                if k<13 or k>28:
                    for j in range(3):
                        oval(s,"rubble",(x,sample(r,.06,1.303),ht+high-.025),
                           (sample(r,.14,.29),.234,sample(r,.069,.169)),6,4,.29)
        bend(s,lo,k,d)

        if k in (8,9,10,11,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,53,54):
            gap=(-.75,.75,5.48,7.162) if k in (10,14,18,22,26) else None
            incline(s,"caementa" if k%4 else "rubble",k,33.787,44.813,11.412,6.882,.775,gap)
        if k in (8,9,10,11,13,14,16,17,21,22,23,24,25,27,28,29,53,54):
            lo=len(s["v"])
            d=33.708
            w=pitch(k,d)
            arch(s,"pozzolana",w,0,1.314,.42,6.314,11.242,w*.318,21)
            bend(s,lo,k,d)
    finish(s,"ima-arcade",root)

    s=skin()
    # Few remaining sections of the podium wall. Principal passages and
    # the aisle at the senator seats stay open down to arena level.
    for k in range(80):
        if k%20 in (0,19) or k in (1,2,3,4,5,6,7,21,22,35,38,53,57,61,62,65,70,78):continue
        lo=len(s["v"])
        d=48.531
        w=pitch(k,d)
        length=sample(r,1.966,3.21)
        h=sample(r,2.631,4.276)
        x0=-w/2+.116
        x1=w*sample(r,.16,.512)
        key="old" if k%2 else "pozzolana"
        box(s,key,((x0+x1)/2,length/2,(.38+h)/2),(x1-x0,length,h-.38),bevel=.121)
        if sample(r)<.63:
            box(s,"tufa",(.175*w,.18,1.52),(.635*w,1.772,2.193))
        for i in range(23):
            x=sample(r,x0+.058,x1-.057)
            y=sample(r,.089,length-.089)
            oval(s,"caementa" if i%2 else "tufo",(x,y,h),
                 (sample(r,.113,.47),sample(r,.241,.391),sample(r,.084,.246)),7,4,.209)
        if k%5==1:
            box(s,"tivoli",(0,length,2.047),(1.628,.274,2.921),bevel=.072)
        bend(s,lo,k,d)
    finish(s,"podium-ruins",root)

# Assembly: tribunal
def tribunal(root):
    r=[719]
    s=skin()
    # Small anastylosis on the east side. Individual marble slabs remain
    # separated by open joints and the surviving treads are incomplete.
    for k in range(1,8):
        d=33.89
        w=pitch(k,d)
        h=10.932
        lo=len(s["v"])
        arch(s,"tufa",w,.06,10.99,.42,4.13,6.24,w*.301,25)
        for side in (-1,1):
            x=side*(w*.401)
            box(s,"pozzolana",(x,4.0,6.529),(w*.177,7.915,1.555))
        loft(s,"rubble",[[(-w*.5,0,6.21),(w*.5,0,6.21),(w*.5,12.52,6.21),(-w*.5,12.52,6.21)],
            [(-w*.5,0,h),(w*.5,0,h),(w*.5,12.52,6.32),(-w*.5,12.52,6.32)]],smooth=False,caps=True)
        if k<6:
            arch(s,"rubble",w,10.916,15.918,.42,3.36,5.105,w*.322,24)
            loft(s,"caementa",[[(-w*.5,10.916,5.074),(w*.5,10.916,5.074),
                                (w*.5,15.91,5.074),(-w*.5,15.91,5.074)],
                               [(-w*.5,10.916,6.892),(w*.5,10.916,6.892),
                                (w*.5,15.91,5.155),(-w*.5,15.91,5.155)]],smooth=False,caps=True)
        if k<=5:
            for i in range(7):
                y=10.324+i*.796
                z=7.216-.292*i
                if k==1:
                    for j in range(3):
                        box(s,"grit",(0,y+j*.262,z-j*.097),(w,.274,.211))
                else:
                    for j in range(3):
                        if (i,k,j) in ((0,5,2),(5,5,2),(6,2,0)): continue
                        size=w/3-.071
                        xx=(j-1)*w/3+sample(r,-.068,.073)
                        h0=z+sample(r,-.082,.06)
                        box(s,"step" if sample(r)<.78 else "calx",(xx,y,h0),(size,.723,.349),
                            az=sample(r,-.081,.081),bevel=.082)
                        if sample(r)<.352:
                            box(s,"calx",(xx,y-.254,h0+.159),(size-.134,.164,.17),bevel=.053)
        bend(s,lo,k,d)
    finish(s,"senators",root)

    s=skin()
    # Surviving stair flights in the interstices of radial load-bearing walls.
    for k in (7,11,28,31,34,43,45,49,52,55,58,62,66,70,73):
        d=17.51
        w=pitch(k,d)
        lo=len(s["v"])
        n=34 if k%3 else 29
        for i in range(n):
            z=10.872+i*.275
            y=9.654-.278*i
            if i>21 and sample(r)<.169: continue
            key="tufo" if k%3 else "pietra"
            box(s,key,(0,y,z),(w*.773,.312,.361),bevel=.028)
        box(s,"pozzolana",(0,5.069,14.98),(w*.774,13.593,.67),tilt=-.778)
        bend(s,lo,k,d)
    for k in (12,31,37,42,48,54,59,63,69,74,78):
        lo=len(s["v"])
        d=35.34
        w=pitch(k,d)
        for i in range(26):
            y=8.343-.311*i
            box(s,"tufo",(0,y,1.067+i*.196),(w*.69,.34,.25))
        box(s,"pozzolana",(0,4.402,3.22),(w*.696,9.906,.554),tilt=-.56)
        bend(s,lo,k,d)
    finish(s,"stair-runs",root)

# Assembly: stylobate
def stylobate(root):
    r=[1321]
    s=skin()
    arcband(s,"gravel",0,80,-5.56,54.86,-.611,-.046,640)
    arcband(s,"sinter",0,80,14.38,54.687,-.05,.393,480)
    arcband(s,"sinter",2.713,41.942,-2.535,14.387,-.05,.183,371)
    arcband(s,"sinter",2.836,41.768,-2.008,14.407,.183,.39,381)
    for k in range(80):
        outer=k in range(3,42)
        for i in range(5):
            a=k-.4999+i*.2
            b=a+.19985
            m="grit" if sample(r)<.77 else "gravel"
            arcband(s,m,a,b,-5.56,-2.535,-.052,0,2)
            if outer and k!=3:
                arcband(s,"tivoli",a,b,-2.544,-2.008,.179,.21,2)
                arcband(s,ash(r),a,b,-2.014,0,.389,.42,2)
            for x0,x1 in ((0,2.37),(2.37,4.763),(4.763,7.382),(7.382,9.55),(9.55,12.03),
                          (12.03,14.4),(14.4,21.594),(21.594,30.5),(30.5,34.5),(34.5,43.8),
                          (43.8,48.7),(48.7,52.3),(52.3,54.66)):
                if not outer and x0<14.4: continue
                m=ash(r) if x0<16 else "grit" if sample(r)<.631 else "gravel"
                arcband(s,m,a,b,x0,x1-.008,.38,.42,2)
        if not outer:
            arcband(s,"gravel" if k in range(44,49) else "grit",k-.5,k+.5,-2.535,14.38,-.047,.004,7)
            arcband(s,"tivoli",k-.5,k+.5,13.755,14.4,-.012,.183,7)
            arcband(s,"straw",k-.5,k+.5,14.174,14.48,.172,.42,7)
            # Discrete marker blocks trace both lost annular passages.
            if k in range(44,49):
                for i in range(93):
                    d=sample(r,-.99,13.69)
                    pos=curia(k+sample(r,-.48,.488),d,.007)
                    oval(s,"tufa" if i%3 else "lava",pos,
                        (sample(r,.079,.236),sample(r,.061,.352),sample(r,.062,.184)),7,4,.31)
            else:
                for d,dd,w in ((-.32,2.831,2.224),(7.25,2.256,2.025)):
                    lo=len(s["v"])
                    rect(s,"rapolano",-w/2,0,-.054,w/2,dd,.076)
                    for j in (-1,1):
                        for u in (0,1):
                            box(s,ash(r),(j*w*.25,(u+.5)*dd*.5,.081),
                               (w*.5-.024,dd*.5-.024,.081),bevel=.025)
                    bend(s,lo,k-.5,d)
        if k%20 not in (19,0) and (k<3 or k>=42):
            arcband(s,"rapolano",k-.308,k+.308,-2.387,-2.266,.009,.021)
    # Seal the narrow transition wedges at the ends of both spurs.
    arcband(s,"grit",2.499,3.502,-2.515,14.431,-.051,.419)
    arcband(s,"grit",41.496,41.972,-2.514,14.426,-.051,.411)
    finish(s,"stylobate",root)

    s=skin()
    # Vaulted margin of the hypogeum and the remaining edge of the podium.
    for k0,k1 in ((1.06,38.94),(41.06,78.94)):
        arcband(s,"bed",k0,k1,53.737,55.19,-6.043,.39,251)
    for i in (-1,1):
        box(s,"black",(i*41.688,0,-3.044),(.58,3.72,5.936))
        for sign in (-1,1):
            box(s,"old",(i*39.92,sign*1.679,-3.05),(3.946,.414,5.772))
        box(s,"bed",(i*39.92,0,-5.932),(3.946,3.53,.234))
    arcband(s,"tufa",0,80,52.65,54.89,.41,.723,441)
    for k in range(80):
        lo=len(s["v"])
        d=54.79
        w=pitch(k,d)
        if k in (0,40):
            # Rectangular portal cap at the main below-grade entrances.
            rect(s,"pietra",-w*.5,.166,-.244,w*.5,1.213,.515)
        else:
            spring=-2.498 if k%4 else -2.725
            a=w*(.276 if k%4 else .19)
            arch(s,"old" if k%5 else "pozzolana",w,.25,1.21,-5.78,spring,.294,a,17)
            voussoir(s,"rose",0,spring,a,a+.181,1.151,1.242,0,pi,17)
            if k%3:
                rect(s,"bed",-a,.397,-5.782,a,.842,spring-.121)
        rect(s,"pozzolana",-w*.5,.15,-.687,w*.5,1.238,.147)
        rect(s,"step",-w*.5,.029,.147,w*.5,1.208,.27)
        for i in range(3):
            box(s,"grit",((i-1)*w/3,-.285,.73),(w/3-.015,1.247,.054))
        bend(s,lo,k,d)
    # Short, dark curved tiers retained at the south corner of the modern deck.
    for i in range(4):
        d=53.25+i*.684
        for j in range(13):
            arcband(s,"old" if j%3 else "pozzolana",68.76+.764*j,69.517+.764*j,
                     d,d+.679,.24,1.775-i*.39,5)
            arcband(s,"tufo",68.76+.764*j,69.517+.764*j,
                     d,d+.676,1.775-i*.39,1.833-i*.39,5)
    finish(s,"arena-wall",root)

# Assembly: hypogeum
def hypogeum(root):
    r=[3037]
    # The floor and the edge are elliptic profiles with 76 x 44 m clear axes.
    s=skin()
    rows=[]
    for a,b,z in ((40.47,24.47,-6.05),(40.47,24.47,-5.776)):
        rows.append([(a*cos(t),b*sin(t),z) for t in circle(0,tau,384)[:-1]])
    loft(s,"bed",rows,smooth=False,caps=True)
    for i in range(70):
        x=i-34.5
        for side in (-1,1):
            w=21.7*sqrt(1-(x/37.85)**2)
            m="lichen" if sample(r)<.171 else "bed"
            box(s,m,(x,w*.5*side,-5.779),(.994,w,.034))
    for i in range(104):
        x=(i-51.5)*.604
        m="lichen" if sample(r)<.424 else "bed"
        box(s,m,(x,0,-5.766),(.603,3.026,.041))
    for i in range(737):
        t=sample(r,0,tau)
        a=sample(r,.027,.98)
        x=37.56*a*cos(t)
        y=21.83*a*sin(t)
        oval(s,"lichen" if i%3 else "gravel",(x,y,-5.743),(.126,.067,.053),6,3,.34)
    finish(s,"hypogeum-bed",root)

    def crown_wall(s,m,path,width,top,crumble):
        rows=[]
        for i,(x,y) in enumerate(path):
            a,b=path[max(0,i-1)]
            c,d=path[min(len(path)-1,i+1)]
            az=atan2(d-b,c-a)
            h=top+sample(r,-.179,.11)+.093*sin(x*1.38+y)
            if crumble:
                h-=1.214*max(0,sin(x*.752-y*.38+.89))**7
                h-=.277*max(0,sin(1.687*x+y*.284))**5
            if abs(y)<8 and -10.2<x<-6.3: h-=.633*(1+sin((x+6.28)*1.79))
            w=width*.5
            row=[]
            for u,z in ((-w,-5.791),(w,-5.791),(w,h-.306),(w*.832,h-.082),(-w*.23,h),
                        (-w*.829,h-.029),(-w,h-.361)):
                v=u+sample(r,-.067,.067)
                row.append((x-v*sin(az),y+v*cos(az),z))
            rows.append(row)
            for j in range(3):
                v=sample(r,-.833,.833)*w
                p=(x-v*sin(az),y+v*cos(az),h-.078)
                oval(s,"caementa" if i%3 else "tufo",p,
                    (sample(r,.067,.194),sample(r,.098,.185),sample(r,.081,.168)),7,4,.331)
            if i%3==1:
                for side in (-1,1):
                    z=sample(r,-4.959,h-.338)
                    p=(x-side*w*sin(az),y+side*w*cos(az),z)
                    box(s,"tufo",p,(.328,.129,.133),az)
                    box(s,"tufa",(p[0],p[1],z-.19),(.47,.083,.15),az)
        loft(s,m,rows,smooth=False,caps=True)

    s=skin()
    # Central axis, first pair of parallel galleries and the ribs of the
    # eastern/western control rooms. Missing bays do not repeat in lockstep.
    for side in (-1,1):
        for y,length,top,width in ((2.191,25.87,-.824,.508),(5.273,28.354,-.49,.574),
                                   (8.838,22.635,-.611,.442),(11.057,20.985,-.513,.468)):
            for i in (-1,1):
                a=1.365 if y>3 else .626
                if i>0: length=min(length,23.82)
                pts=[(x*i,y*side) for x in circle(a,length,ceil((length-a)*3))]
                crown_wall(s,"old" if i<0 else "pozzolana",pts,width,top,y!=5.273)
        for i in (-1,1):
            if i<0:
                crown_wall(s,"tufo",[(i*x,side*(2.179-(x-25.8)*.027)) for x in circle(25.8,37.98,29)],.618,-.732,True)
                crown_wall(s,"old",[(x,side*(1.927+.541*(x+34.65))) for x in circle(-34.65,-28.254,27)],.589,-1.026,False)
                crown_wall(s,"tufo",[(x,side*(8.75-.234*(-x-22.625))) for x in circle(-25.974,-22.625,11)],.392,-2.649,True)
            for j in range(12):
                x=i*(2.603+j*2.023)
                box(s,"tufa",(x,side*1.765,-5.489),(.728,.714,.536),az=sample(r,-.06,.06),bevel=.071)
                if j%4!=1:
                    box(s,"bed",(x,side*1.667,-5.214),(.241,.238,.028))
        for n,(a,b,w,h) in enumerate(((30.13,15.221,.609,-.97),(33.981,18.021,.567,-1.247),
                                       (36.324,20.461,.562,-1.462))):
            for t0,t1 in ((.64,1.49),(1.636,2.546 if not n else 2.891)):
                if n==2: t1-=.156
                pts=[(a*cos(t),side*b*sin(t)) for t in circle(t0,t1,97)]
                crown_wall(s,"old" if n else "tufa",pts,w,h,True)
            x=.713*a
            y=.701*b
            crown_wall(s,"pozzolana",[(x+t,side*(y-t*.25)) for t in circle(-.139,3.183,11)],w,-1.329,True)
            for j in range(9):
                t=1.664+j*.104
                x=a*cos(t)
                y=side*b*sin(t)
                box(s,"caementa",(x,y,-5.36),(.943,1.125,.848),az=t*side,bevel=.042)
    finish(s,"hypogeum",root)

    s=skin()
    # Arched cross walls over the long underfloor paths and sockets cut
    # into the surrounding piers. Leave the wide axial gallery open.
    for side in (-1,1):
        for offset,width,j0,j1,delta in ((3.762,3.02,1,13,1.931),(9.994,2.212,1,10,1.848)):
            for direction in (-1,1):
                for i in range(j0,j1+1):
                    if (i,side,direction) in ((8,1,-1),(11,-1,-1),(6,-1,1)):continue
                    x=direction*(.647+i*delta)
                    lo=len(s["v"])
                    h=sample(r,-1.776,-.92)
                    spring=sample(r,-4.392,-3.97)
                    radius=min(.89,width*.347)
                    m="tufo" if i%5 else "pozzolana"
                    arch(s,m,width,-.202,.202,-5.782,spring,h,radius,17)
                    for sign in (-1,1):
                        voussoir(s,"rose",0,spring,radius,radius+.198,sign*.203-.027,sign*.203+.028,0,pi,18)
                        for j in range(6):
                            if sample(r)<.548:
                                scars(s,r,sample(r,-.504,.504),-.206,sample(r,-2.675,h-.138),.046,.052)
                    for j in range(8):
                        u=(j-3.5)*width/8
                        box(s,"caementa",(u,0,h+.013),(width/8+.022,.432,sample(r,.107,.292)))
                        if sample(r)<.811:
                            oval(s,"tufa",(u,-.03,h+.116),(.176,.146,.143),7,4,.25)
                        for n in range(3):
                            v=sample(r,-.184,.181)
                            oval(s,"rubble" if n%2 else "tufo",
                               (u+sample(r,-.138,.142),v,h+sample(r,.041,.219)),
                               (.126,.119,sample(r,.084,.174)),7,4,.25)
                    for j in range(lo,len(s["v"])):
                        u,v,z=s["v"][j]
                        s["v"][j]=(x-v,side*offset+u,z)
                    if i%3!=0:
                        box(s,"pietra",(x+.208,side*(offset-width*.39),-4.987),(.615,.559,1.542),bevel=.084)
        # Arrises and the masonry lift pits outside the straight galleries.
        for i in range(16):
            t=.815+i*.123
            a=31.86*cos(t)
            b=side*16.681*sin(t)
            az=atan2(-16.681*cos(t)*side,31.86*sin(t))
            box(s,"tufa",(a,b,-4.104),(.619,2.58,sample(r,2.748,3.813)),az)
            for n in range(3):
                box(s,"pozzolana",(a+cos(az)*.401,b+sin(az)*.401,-5.364+n*.493),
                    (.335,1.893,.431),az)
    for side in (-1,1):
        for x in (-25.137,-20.225,-7.456,3.056,13.718):
            lo=len(s["v"])
            arch(s,"old",3.611,-.426,.43,-5.78,-3.72,-.817,1.049,25)
            for j in range(17):
                a=j*pi/17
                voussoir(s,"tufa",0,-3.72,1.039,1.391,-.461,-.417,a,a+pi/17-.008,3)
            for j in range(26):
                oval(s,"caementa",(sample(r,-1.774,1.718),sample(r,-.336,.338),-.806),
                    (.184,.106,sample(r,.093,.375)),7,4,.28)
            for j in range(lo,len(s["v"])):
                u,v,z=s["v"][j]
                s["v"][j]=(x-v,side*3.773+u,z)
    finish(s,"lift-wells",root)

# Assembly: floor
def floor(root):
    # Segmental modern floor and narrow rim, kept separate from the hypogeum.
    s=skin()
    arcband(s,"step",0,80,55.457,56,.228,.319,640)
    finish(s,"arena-lip",root)
    s=skin()
    cut=20.04
    t=acos(cut/38.04)
    xy=[(38.04*cos(a),22.07*sin(a)) for a in circle(-t,t,144)]
    prism(s,"dust",xy,-.13,.24)
    # Galvanised cradle, cross-beams and balustrade, visible from below.
    for i in range(5):
        x=cut+.254+i*3.411
        half=sqrt(1-(x/38)**2)*22-.116
        box(s,"iron",(x,0,-.342),(.362,half*2,.428))
        n=max(1,int(half/4.1))
        for j in range(-n,n+1):
            y=j*3.96
            if abs(y)<1.61: y=1.922
            box(s,"russet",(x,y,-3.151),(.197,.218,5.371))
            for z in (-5.649,-.765):
                box(s,"iron",(x,y,z),(.435,.461,.186))
            for sign in (-1,1):
                beam(s,"iron",(x,y,-1.74),(x,y+sign*1.09,-.542),.134,.143)
    for i in range(-18,19):
        y=i*1.011
        b=38.002*sqrt(1-(y/22.02)**2)
        box(s,"iron",((cut+b)/2,y,-.133),(b-cut,.102,.115))
    span=22*sqrt(1-(cut/38)**2)
    for z,width in ((.313,.052),(1.183,.037),(1.357,.083)):
        box(s,"russet",(cut+.064,0,z),(width,span*2,width))
    for i in range(29):
        y=-span+span*2*i/28
        box(s,"russet",(cut+.063,y,.789),(.065,.067,1.128))
        box(s,"bar",(cut+.096,y,.261),(.171,.153,.046))
        if i<28:
            for j in range(1,6):
                box(s,"iron",(cut+.066,y+j*span/84,.756),(.017,.018,.891))
    for side in (-1,1):
        for j in range(10):
            a=(j+1.1)*.082*side
            b=a+.08*side
            p=(37.752*cos(a),21.798*sin(a),.564)
            q=(37.752*cos(b),21.798*sin(b),.564)
            beam(s,"calx",p,q,.47,.642)
    finish(s,"arena-deck",root)

    s=skin()
    # Excavation access. Weathering steel frame with independent hardwood boards.
    for i in range(115):
        x=-36.86+i*.451
        box(s,"oak",(x,.023,-5.242),(.439,1.607,.093))
        if i%4==1:
            for sign in (-1,1):
                box(s,"russet",(x,.751*sign,-4.773),(.043,.052,1.146))
                box(s,"iron",(x,.57*sign,-5.525),(.078,.076,.532))
                for j in (0,1):
                    drum(s,"iron",.017,-5.194,-5.185,8,(x+j*.119,.63*sign,0))
    for j in (-1,1):
        box(s,"iron",(-11.09,j*.583,-5.356),(51.877,.105,.116))
        for z in (-4.175,-4.559,-4.87):
            rod(s,"russet",(-36.418,j*.748,z),(14.41,j*.748,z),.031 if z>-4.4 else .013,8)
    # The final approach descends under the short arena deck.
    for i in range(8):
        box(s,"oak",(14.91+i*.366,0,-5.279-i*.056),(.361,1.574,.106))
    # Crossing and inspection platform beside the restored edge.
    for side in (-1,1):
        for j in range(61):
            box(s,"cedar",(.043,side*(.856+j*.256),-2.81),(.941,.249,.087))
        for sign in (-1,1):
            box(s,"iron",(sign*.417,8.135*side,-2.892),(.084,16.19,.147))
            for z in (-1.762,-2.219):
                rod(s,"bar",(sign*.441,side*.775,z),(sign*.441,side*16.286,z),.032,8)
            for j in range(11):
                box(s,"russet",(sign*.442,side*(.96+j*1.584),-2.291),(.048,.049,1.131))
                if j%3==0:
                    box(s,"iron",(sign*.421,side*(.96+j*1.584),-4.317),(.143,.144,2.992))
    for x in (-1.23,1.23):
        for y in (-1.155,1.155):
            box(s,"iron",(x,y,-4.225),(.165,.177,3.017))
    box(s,"cedar",(0,0,-2.812),(2.727,2.698,.156))
    finish(s,"walkways",root)

# Assembly: grilles
def grilles(root):
    # The varying gates sit behind the plane of each arch.
    for door in range(2):
        d=14.652 if door else .638
        src=None
        for k in (list(range(42,80))+[0,1,2] if door else range(6,40)):
            if k in (20,39,43,58,59,60,76): continue
            at=curia(k,d)
            az=bearing(k,d)
            f=1 if not door else pitch(k,d)/5.673
            if src:
                repeat(src,root,at,az,(f,1,1))
                continue
            s=skin()
            w=3.406 if door else 4.386
            n=23 if door else 29
            for j in range(n+1):
                x=w*(j/n-.5)
                rod(s,"bar",(x,0,.43),(x,0,5.029),.024,8)
                taper(s,"iron",[(x,0,4.992),(x,0,5.067),(x,0,5.205)],.046,.002,7)
                for z in (1.076,4.624):
                    box(s,"link",(x,-.022,z),(.075,.047,.081),bevel=.009)
                    rod(s,"iron",(x,-.042,z),(x,-.059,z),.021,6)
            for z in (.676,1.076,2.766,4.624,4.959):
                box(s,"bar",(0,.016,z),(w,.078,.077))
            for i in (-1,1):
                box(s,"iron",(i*.058,.005,2.732),(.072,.098,4.596))
                box(s,"iron",(i*.233,-.026,2.623),(.308,.137,.193))
            src=finish(s,"caelian-grille" if door else "cancellus",root,at,az)
            src.scale.x=f
    s=skin()
    for level,d,lo,hi in ((0,54.845,.754,1.754),(1,30.821,12.808,13.492),
                         (2,26.996,11.01,12.108),(3,14.653,12.547,13.531)):
        for k in range(80):
            if level==0 and (k>67 or k<13 or k in (20,39,40,41,60)): continue
            if level==1 and not k%20: continue
            if level==2 and k not in (1,2,3,14,17,26,27,43,45,46,47,60,61,62,70): continue
            if level==3 and (k<43 or k in (53,59,60,75,76)): continue
            for z,radius in ((hi,.033),(hi-.344,.014),(hi-.715,.011)):
                path=[curia(k+x*.25,d,z) for x in (-2,-1,0,1,2)]
                taper(s,"russet" if level==0 else "bar",path,radius,radius,7)
            n=3 if level else 2
            for i in range(n):
                a=k-.5+i/n
                rod(s,"iron",curia(a,d,lo-.126),curia(a,d,hi),.025,8)
                box(s,"iron",curia(a,d,lo+.008),(.16,.162,.027))
    for k in range(4,40):
        for z,d in ((12.836,1.946),(24.857,1.788)):
            if k>38 and z>14:continue
            rod(s,"iron",curia(k-.426,d,z),curia(k+.426,d,z),.029,7)
            rod(s,"iron",curia(k,d,z-1.122),curia(k,d,z),.028,7)
    finish(s,"gallery-rails",root)

# Assembly: foundations
def foundations(root):
    # Load-transfer zone below the piazza, drawn as a sectional plinth,
    # ending at the exposed cellar floor. The deeper foundation is omitted.
    s=skin()
    for a,b,d,e,z,m in ((-3.11,-4.314,-5.985,-5.745,-5.744,"bed"),
                         (-4.314,-4.706,-5.745,-5.501,-5.501,"sinter"),
                         (-4.706,-5.222,-5.501,-1.055,-1.055,"gravel"),
                         (-5.222,-5.555,-1.055,-.599,-.599,"sinter")):
        rows=[]
        for k in circle(0,80,480):
            rows.append([curia(k,a,d),curia(k,53.737,d),curia(k,53.737,z),curia(k,b,e)])
        loft(s,m,rows,smooth=False)
    finish(s,"below-grade",root)
    # Roman iron clamps, repair joints and tie lines on the high inner elevation.
    s=skin()
    r=[671]
    for k in range(4,37):
        lo=len(s["v"])
        w=pitch(k,1.56)
        e=w/2
        if k in range(11,31):
            if k>=12 and k<=26:
                for i in range(2):
                    z=34.31+i*2.04
                    rect(s,"old",-e,.052,z,e,1.421,z+2.038)
                rect(s,"cocciopesto",-e,.075,33.523,e,5.671,34.366)
                rect(s,"drab",-e,1.186,38.347,e,1.479,38.496)
                if 13<=k<=25:
                    for j in (-1,1):
                        y=sample(r,5.206,5.383)
                        x=e*j*.866
                        rod(s,"iron",(x,.031,36.047),(x,y,34.246),.059,9)
                        rod(s,"bar",(x,.052,36.239),(x,y+.224,34.411),.044,8)
                        box(s,"iron",(x,y,34.306),(.508,.531,.181))
                        box(s,"iron",(x,1.43,35.61),(.58,.18,.83))
                if k not in (12,26):
                    rect(s,"rose",-e,5.432,33.291,e,5.75,34.864)
                    rect(s,"sinter",-e,5.405,34.842,e,5.803,34.968)
                for j in range(9):
                    box(s,"tufo" if j%3 else "rubble",((j-4)*w/9,3.493,34.369),
                        (w/9-.014,3.718,.037))
            if k in range(10,32) and k>26:
                rect(s,"tufo",-e,.017,33.583,e,1.22,34.33)
        # Broken masonry shelves seen behind the upper cornice.
        if k%3 or k in (4,30,33):
            for i in range(5):
                x=(i-2)*w/5
                h=sample(r,.261,1.543)
                box(s,"drab" if i%2 else "pietra",(x,.033,44.907+h*.5),(w/5-.014,.546,h))
                for j in range(4):
                    oval(s,"tufa",(x+sample(r,-.53,.54),.219,44.907+h),
                         (.258,.182,.128),7,4,.328)
        for z in (36.26,39.561,42.817):
            for i in (-1,1):
                x=i*w*.404
                box(s,"bed",(x,.036,z),(.286,.171,.24))
                if k%4:
                    box(s,"tufo",(x,.107,z-.181),(.434,.212,.154))
        bend(s,lo,k,1.56)
    finish(s,"attic-ties",root)

    s=skin()
    # Surviving high floors, iron fencing and intermittent staircases.
    for k in range(4,40):
        lo=len(s["v"])
        w=pitch(k,7.387)
        if k in range(12,27):
            for j in range(13):
                x=(j-6)*w/13
                box(s,"step" if j%4 else "drab",(x,4.5,32.85),(w/13-.018,5.19,.099))
            rect(s,"tufo",-w/2,6.58,30.26,w/2,7.204,33.42)
            box(s,"sinter",(0,6.863,33.46),(w,.777,.177))
            box(s,"iron",(0,6.83,34.09),(w,.055,.066))
            for i in range(6):
                box(s,"iron",((i-2.5)*w/6,6.83,33.727),(.041,.062,.774))
        elif k<39:
            for j in range(8):
                dt=sample(r,.038,.184)
                box(s,"tufo",((j-3.5)*w/8,1.041,22.38),(w/8-.013,2.05,dt+.115))
            if k in (28,32,35,37,7,10,11):
                for i in range(22):
                    box(s,"pietra",(0,5.71-.244*i,22.298+i*.185),(w*.73,.271,.202))
                box(s,"tufo",(0,3.086,23.925),(w*.791,6.933,.503),tilt=-.65)
            if k in (27,29,31,34,36,38,11,8,6):
                x=w*.337
                box(s,"old",(x,.906,24.658),(w*.25,2.176,5.09))
                for j in range(19):
                    oval(s,"rubble",(x+sample(r,-.59,.607),sample(r,-.15,1.98),27.153),
                         (.213,.322,.167),7,4,.275)
        bend(s,lo,k,7.387)
    finish(s,"upper-balcony",root)

# Assembly: fragments
def fragments(root):
    r=[93661]
    # Tufts of spontaneous vegetation and weathered blocks in the hypogeum.
    # A few scattered geological types share a mesh, their placement is unique.
    for i in range(6):
        s=skin()
        for j in range(24):
            a=sample(r,0,tau)
            rho=sample(r,0,.164)
            h=sample(r,.063,.206)
            width=sample(r,.008,.029)
            dx,dy=cos(a),sin(a)
            x,y=rho*dx,rho*dy
            bendx,bendy=sample(r,.041,.136)*dx,sample(r,.041,.136)*dy
            mid=x+bendx*.365,y+bendy*.365
            key=("weed","lichen","weed","lichen")[int(sample(r,0,4))]
            tip=(x+bendx,y+bendy,h)
            v=(mid[0]+width*dy,mid[1]-width*dx,h*.61)
            u=(mid[0]-width*dy,mid[1]+width*dx,h*.61)
            solid(s,key,[(x,y,-.037),v,tip,u])
            solid(s,key,[(x,y,-.037),u,tip,v])
        for j in range(9):
            rad=sample(r,.047,.151)
            oval(s,"rubble" if j%3 else "tufo",(sample(r,-.195,.196),sample(r,-.181,.182),.023),
                 (rad,rad*.771,rad*.615),7,4,.261)
        src=None
        for j in range(49):
            side=-1 if j%2 else 1
            if j<37:
                x=sample(r,-33.42,17.64)
                y=sample(r,.837,1.66)*side
                if j%4==2:
                    y=sample(r,5.729,11.813)*side
                    x*=.79
                pt=x,y,-5.742
            else:
                k=sample(r,16,68)
                pt=curia(k,53.46,.704)
            size=sample(r,.414,1.541)
            if src:
                repeat(src,root,pt,sample(r,0,pi),size)
            else:
                src=finish(s,"seeds",root,pt)
    s=skin()
    for side in (-1,1):
        y=side*1.915
        for i in range(79):
            x=-25.262+.58*i
            z=sample(r,-4.762,-2.444)
            if sample(r)<.47: continue
            key=ash(r) if i%3 else "tufo"
            for j in range(3):
                box(s,key,(x+sample(r,-.29,.26),y,z+j*.106),
                     (sample(r,.224,.54),sample(r,.105,.202),.092),az=sample(r,-.06,.06))
            for j in range(14):
                oval(s,"tufo" if j%3 else "rubble",
                    (x+sample(r,-.236,.243),y,z+sample(r,-.436,.298)),
                    (sample(r,.052,.147),.092,.1),6,3,.232)
        # Masonry blocks along the two outboard galleries.
        for i in range(75):
            t=1.01+i*.024
            x,y=35.789*cos(t),20.122*sin(t)*side
            az=atan2(-20.122*cos(t)*side,35.789*sin(t))
            if i%3:
                for j in range(4):
                    box(s,"tufa" if j%3 else "caementa",(x,y,-5.338+.591*j),
                        (.737,.87,.58),az,bevel=.069)
    finish(s,"wall-clasts",root)

    # Remaining stone stubs and the shallow stones along the break edge.
    s=skin()
    for k in range(80):
        if k%20 in (0,19) or k in (1,2,3,4,5,6,7):continue
        for j in range(19):
            at=curia(k+sample(r,-.39,.391),sample(r,47.508,51.312),.407)
            oval(s,"rubble" if j%3 else "tufa",at,(sample(r,.078,.34),.222,sample(r,.09,.36)),
                 7,4,.321)
        if k in (12,15,22,23,31,34,35,38,41,48,53,57,61,65,70,78):
            lo=len(s["v"])
            for j in range(5):
                x=sample(r,-.985,.986)
                y=sample(r,.056,1.32)
                d=sample(r,.336,.876)
                box(s,"old",(x,y,.43+d*.5),(.861,.749,d),az=sample(r,-.13,.143),bevel=.11)
            bend(s,lo,k,49.117)
    finish(s,"stone-scatter",root)

# Assembly: patina
def patina(root):
    erosion("Travertino",{"tivoli":.294,"straw":.263,"rapolano":.284,
            "pietra":.441,"drab":.455,"sinter":.473,"calx":.25},5.946,640,326,False)
    erosion("Laterizio",{"tile":.311,"rose":.361,"cocciopesto":.411,
            "old":.485,"pozzolana":.452,"tufa":.48,"tufo":.36},2.439,432,488,True)

def erosion(name,selected,period,n,seed,brick):
    # A continuous, scale-aware texture. Deep grout is resolved in the
    # normal map and round clamp marks in geometry, not black outlines.
    stream=[seed]
    def field(w,h):
        # Periodic value noise with different scales for brush, stone and grit.
        grid=[[sample(stream,-1.63,1.63) for _ in range(w)] for _ in range(h)]
        result=[]
        weights=[]
        for i in range(n):
            x=i*w/n
            t=x-int(x)
            weights.append((int(x),(int(x)+1)%w,t*t*(3-2*t)))
        for j in range(n):
            y=j*h/n
            f=y-int(y)
            f=f*f*(3-2*f)
            a,b=grid[int(y)],grid[(int(y)+1)%h]
            row=[c+(d-c)*f for c,d in zip(a,b)]
            result.extend(row[x]+(row[u]-row[x])*k for x,u,k in weights)
        return result


    grain=field(n,n)
    fleck=field(173,173)
    pores=field(182,113 if not brick else 122)
    broad=field(13,10)
    small=field(46,39)
    soot=field(93,6)
    drips=field(24,5)
    erosion=field(31,68)
    count=28 if brick else 8
    ht=period/count
    seams=[(int(sample(stream,9,13) if brick else sample(stream,4,7)),sample(stream)) for _ in range(count)]
    colours=[[sample(stream,-1,1) for _ in range(15)] for _ in range(count)]
    colour=[]
    heights=[]
    for i in range(n*n):
        u=(i%n)/n
        v=(i//n)/n
        a,b,c=grain[i],fleck[i],pores[i]
        y=(v*count+.014*small[i]+.012*b+.009*erosion[i])%count
        row=int(y)
        s,t=seams[row]
        xx=(u*s+t+.018*small[i]+.012*c)%s
        tint=colours[row][int(xx)]
        joint=min(min(y-row,1-y+row)*ht,min(xx-int(xx),1-xx+int(xx))*period/s)
        line=exp(-((joint/(.0126 if brick else .021))**2))
        edge=exp(-((joint/(.025 if brick else .054))**2))
        rind=max(0,-.63-erosion[i]*.45-c*.468+.34*small[i]-.189*b)
        cavity=max(0,-1.115-.66*a-.31*b-.64*c)
        dirt=max(0,-.28+.58*drips[i]-.366*soot[i]-.46*broad[i]+.25*small[i])
        k=1 if brick else .39
        tone=.859+.039*a+.048*b+.036*c+.08*small[i]+.084*broad[i]+.087*tint
        tone-=.24*cavity+.243*rind+.16*dirt+.151*line*(1-k)+.072*edge
        tone=.896+(tone-.854)*(.84 if brick else .578)
        warm=tint*.044+.024*c-.054*dirt
        if brick:
            tone+=.065*line
            warm*=1.35
        t=min(1,max(.09,tone))
        colour.extend((min(1,t+warm*.287),min(1,t-warm*.227),min(1,t-warm*.375),1.))
        h=.217*a+.287*b+.281*c+.39*small[i]+.92*broad[i]+.142*soot[i]
        heights.append(h+.252*tint-1.086*cavity-1.69*rind-1.256*line-.892*edge)
    normals=[]
    for i in range(n*n):
        j=i//n*n
        x=heights[j+(i-1)%n]-heights[j+(i+1)%n]
        y=heights[i-n]-heights[(i+n)%(n*n)]
        den=.5/sqrt(1+x*x+y*y)
        normals.extend((.5+x*den,.5+y*den,.5+den,1.))
    maps=[]
    for label,data in [("grain",colour),("relief",normals)]:
        img=bpy.data.images.new(name+" "+label,n,n,alpha=False)
        if label=="relief":
            img.colorspace_settings.name="Non-Color"
        img.pixels.foreach_set(data)
        img.update()
        img.pack()
        maps.append(img)

    active=set()
    for key,weight in selected.items():
        if key not in materials: continue
        mat=materials[key]
        active.add(mat)
        nt=mat.node_tree
        bs=next(t for t in nt.nodes if t.type=="BSDF_PRINCIPLED")
        mul=nt.nodes.new("ShaderNodeMix")
        mul.data_type="RGBA"
        mul.blend_type="MULTIPLY"
        mul.inputs[0].default_value=1.
        mul.inputs[6].default_value=bs.inputs["Base Color"].default_value
        mul.location=(-490,390)
        nt.links.new(mul.outputs[2],bs.inputs["Base Color"])
        normal=nt.nodes.new("ShaderNodeNormalMap")
        normal.location=(-490,-40)
        normal.inputs[0].default_value=weight
        nt.links.new(normal.outputs[0],bs.inputs["Normal"])
        for i,dest in enumerate([mul.inputs[7],normal.inputs[1]]):
            tex=nt.nodes.new("ShaderNodeTexImage")
            tex.image=maps[i]
            tex.location=(-862,390-i*430)
            nt.links.new(tex.outputs[0],dest)

    for mesh in {o.data for o in workshop["scene"].objects if o.type=="MESH"}:
        slots=[mat in active for mat in mesh.materials]
        if not any(slots): continue
        uv=mesh.uv_layers.get("Masonry") or mesh.uv_layers.new(name="Masonry")
        st=[0.]*(len(mesh.loops)*2)
        uv.data.foreach_get("uv",st)
        xyz=[tuple(v.co) for v in mesh.vertices]
        for f in mesh.polygons:
            if not slots[f.material_index]: continue
            x,y,z=map(abs,f.normal)
            u=1 if x>max(y,z) else 0
            v=1 if z>max(x,y) else 2
            first=f.loop_start
            for k,j in enumerate(f.vertices):
                st[2*(first+k)]=xyz[j][u]/period
                st[2*(first+k)+1]=xyz[j][v]/period
        uv.data.foreach_set("uv",st)
        mesh.update()

# Assembly: surfaces
def surfaces(root):
    root.location.z=6.05
    masonry_surface("Conglomerate",{"bed":.37,"gravel":.45,"rubble":.713,
        "caementa":.686,"grit":.433,"dust":.392,"step":.21},"rock",2.83,416,3209)
    for o in workshop["scene"].objects:
        k=o.get("part")
        if k in ("porta","portico","loggia","tuscan","ionic","corinthian","lesene",
                "velarium","cancellus","stern","valadier","attic-ties","upper-balcony"):
            o["display_layer"]="envelope"
        elif k in ("ambulacrum","vaults","passage","gallery-rails"):
            o["display_layer"]="portico"
        elif k=="arena-deck":
            o["display_layer"]="deck"
        elif k in ("seeds","wall-clasts","arena-wall","arena-lip","walkways","hypogeum-bed","hypogeum","lift-wells"):
            o["display_layer"]="hypogeum"
        elif k in ("below-grade","stylobate"):
            o["display_layer"]="footing"
        elif k!="colosseum":
            o["display_layer"]="stands"
