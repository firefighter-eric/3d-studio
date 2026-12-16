"""Midnight AirPods Max 2, measured in mm. The two headphones in Apple's
dimension drawing use different pivots. Here the arms stay vertical and the
earpieces share the front elevation's resting angle, not a separate side pose.
"""
A_TILT=radians(28)
ARC=[(15.89,37.18,45.89),(15.92,37.773,46.629),(16.522,38.168,47.033),
     (19.691,40.001,48.995),(23.676,41.576,49.971),(26.637,41.795,50.172),
     (29.136,41.566,49.958),(32.474,40.707,48.391),(35.472,37.966,45.279),
     (37.233,34.831,41.019),(38.771,29.156,34.039),(39.566,22.811,25.333),
     (40.077,13.109,13.941),(40.186,6.61,7.03),(40.218,.037,.044)]


def contour_stations():
    p=[ARC[0],ARC[0],*ARC,ARC[-1],ARC[-1]]
    samples=[]
    for i in range(1,len(p)-2):
        for t in steps(0,1,8)[:-1]:
            weights=((1-t)**3,4-6*t*t+3*t**3,1+3*t+3*t*t-3*t**3,t**3)
            samples.append(tuple(sum(w*a[j] for w,a in zip(weights,p[i-1:i+3]))/6 for j in range(3)))
    return samples


SHELL=contour_stations()
LEVEL=max(z+u*sin(A_TILT)/cos(A_TILT) for u,y,z in SHELL)
P=2.738


def finishes():
    m.update({
        'night':paint('Midnight aluminium','3c4550',.409,.516,.147,coat=.079),
        'band':paint('Headband coating','32363e',.564,.052,.084),
        'wire':paint('Mesh canopy','333741',.695,.064),
        'steelarm':paint('Steel arm','c7cad0',.171,.977,coat=.256),
        'knob':paint('Digital Crown','424e5c',.343,.627,.141,coat=.122),
        'touch':paint('Crown insert','202b36',.438,.259,coat=.012),
        'knitted':paint('Cushion textile','444a55',.767,.017,.94,'knit'),
        'bead':paint('Ear cushion foot','272c35',.638,.08,.449,'twill'),
        'slot':paint('Grille','11171d',.59,.32,.735,'twill'),
        'led':paint('Unlit LED','d2cec3',.29,.129,coat=.32),
    })


def oval(a,r,h,p=P):
    c,s=cos(a),sin(a)
    k=(abs(c)**p+abs(s)**p)**(-1/p)
    return r*c*k,h*s*k


def shell_ring(s,u,r,h,n=256):
    return [(s*u,*oval(t,r,h,2+(P-2)*soft(h/33))) for t in steps(0,tau,n)[:-1]]


def side_surface(u,z):
    r,h=profile(SHELL,u)
    return r*max(0,1-abs(z/h)**P)**(1/P)


def ceiling(u,y):
    r,h=profile(SHELL,u)
    return h*(1-abs(y/r)**P)**(1/P)


def ear_pad(s):
    # A rolled fabric envelope returns to a separate rubber foot. The UV
    # pitch follows actual distance around both the ear and the cross-section.
    a_steps=steps(0,tau,264)
    t_steps=steps(0,tau,92)
    verts,uv=[],[]
    along=0
    for i,t in enumerate(t_steps):
        across=0
        x=6.363+10.613*signed(cos(t),1.057)
        f=signed(sin(t),1.032)
        r,h=29.524+9.834*f,37.49+9.966*f
        if i:
            along+=hypot(x-last_x,h-last_h)
        last_x,last_h=x,h
        for j,a in enumerate(a_steps):
            y,z=oval(a,r,h,2.685)
            if j:
                across+=hypot(y-last_y,z-last_z)
            last_y,last_z=y,z
            u=x+.989*(abs(z)/38.5)**4.175*max(0,-cos(t))
            verts.append((s*u,y,z))
            uv.append((across/24,along/24))
        uv[-len(a_steps):]=[(10*u*24/across,v) for u,v in uv[-len(a_steps):]]
    # Integer repeats minimise visible joins along the knitted fold.
    uv=[(u,round(along/24)*v/(along/24)) for u,v in uv]
    n=len(a_steps)
    faces=[(a,a+1,a+n+1,a+n) for i in range(len(t_steps)-1)
           for j in range(n-1) for a in [i*n+j]]
    mesh('Acoustic memory cushion',verts,faces,m['knitted'],uv=uv,flip=s<0)
    foot=[(14.169,33.894,42.49),(14.284,35.532,43.87),(14.837,36.812,45.44),
          (15.873,37.399,46.02),(16.1,37.44,46.076),(16.3,36.849,45.72)]
    sections('Pad mounting welt',[shell_ring(s,*p) for p in foot],m['bead'],reverse=s<0)
    # Dark acoustic fabric has a denser weave in the shape of an L or R.
    name='right' if s>0 else 'left'
    mat=paint('Acoustic fabric '+name,'202731',.74,display=name)
    rows=[shell_ring(s,13.798-.87*t*t,24.76*t,33.126*t,144) for t in steps(.003,1.,28)]
    verts=[v for row in rows for v in row]
    uv=[(.5-s*y/48,.5+z/64) for _,y,z in verts]
    mesh('Driver cloth '+name,verts,strips(len(rows),144),mat,uv=uv,flip=s<0)


def vents(shell,s):
    # Project the cutters along the transverse direction. Both ends of each
    # acoustic slot follow the tight radius of the return, including its liner.
    for front,u,z,w,h in [(-1,25.673,39.81,1.542,3.95),(-1,25.713,-40.68,.713,6.39),
                          (-1,25.713,-45.865,.729,1.661),(1,23.992,-38.133,.851,6.337)]:
        c=Vector((s*u,front*side_surface(u,z),z))
        def point(x,y,t):
            return (s*(u+x),front*(side_surface(u+x,z+y)+t),z+y)
        def wall(name,profile,mat):
            rows=[[point(x,y,t) for x,y in outline(w-d,h-d,(w-d)*.484,10)]
                  for t,d in profile]
            return sections(name,rows,mat,reverse=s*front>0)
        # Keep the recessed bottom locally curved rather than triangulating
        # a nonplanar cap across its entire length.
        recess(shell,panel('Inlet tooling',c+Vector((0,-front*1.55,0)),w,h,w*.488,
                            15.,m['gap'],.026,(0,front,0),steps=9))
        wall('Machined inlet',[(-7.18,.04),(-.15,.04),(-.093,.086),(-.108,.153),
                               (-.222,.189),(-.41,.19)],m['gap'])
        rows=[[point(x,y,-.303) for x in steps(-.5*w+.108,.5*w-.108,7)]
              for y in steps(-.5*h+.069,.5*h-.069,26)]
        quad('Wind screen',rows,m['slot'],normal=(0,front,0))
    if s>0:
        u=26.78
        usb_c(shell,(u,0,-ceiling(u,0)),D,90,4.5)
        y=9.71
        at=(u,y,-ceiling(u,y))
        axis=(0,.098,-.995)
        disc('Status window',at,.538,.096,m['gap'],axis)
        disc('Indicator core',Vector(at)+Vector(axis)*.048,.446,.033,m['led'],axis)

def controls(shell):
    # Resolve each local normal against the dome; the offset of the crown from
    # the pivot gives it a second tilt, independent of the global cup angle.
    for dial in (True,False):
        y=-16.629 if dial else 17.379
        u=26.33 if dial else 25.992
        base=Vector((u,y,ceiling(u,y)))
        ax=Vector(((ceiling(u-.01,y)-ceiling(u+.01,y))*50,
                   (ceiling(u,y-.01)-ceiling(u,y+.01))*50,1)).normalized()
        side=Vector(R)
        d=ax.cross(side).normalized()
        group('Digital Crown' if dial else 'Listening mode',base-ax*(.228 if dial else .12),Matrix((d.cross(ax),d,ax)).transposed())
        if dial:
            recess(shell,disc('Crown socket',(0,0,-.571),4.795,2.62,m['gap'],T,.089,128))
            disc('Dial well',(0,0,-1.222),4.788,1.196,m['gap'],T)
            disc('Inner spindle',(0,0,-.458),3.386,1.516,m['alloy'],T)
            # Fine flutes cross the crown radius and fade at the insert seat.
            knurl=[(3.752,-.484,0),(4.34,-.454,0),(4.498,-.394,0),
                   (4.546,-.314,0),(4.556,-.22,0),(4.556,.705,0),(4.556,.783,.64),
                   (4.556,.86,1),(4.556,1.216,1)]
            for t in steps(.035,pi/2,10):
                knurl.append((3.561+.995*cos(t),1.216+.995*sin(t),1))
            knurl.extend([(3.473,2.211,.47),(3.392,2.211,0),(3.383,2.109,0),
                          (3.32,1.981,0),(3.13,1.938,0),(3.032,-.394,0)])
            count=76*10
            offsets=[-.104*(.5+.5*cos(tau*i/10))**4.931 for i in range(count)]
            lathe('Fluted digital crown',zero,[(r,z) for r,z,_ in knurl],m['knob'],
                  T,count,True,[[v*amp for v in offsets] for _,_,amp in knurl])
            disc('Dark insert',(0,0,2.002),3.361,.32,m['touch'],T,.052,180)
        else:
            recess(shell,panel('Button well',(0,0,-.514),4.079,11.549,2.013,2.726,m['gap'],.125,T))
            panel('Button seal',(0,0,-.96),4.066,11.51,2.,1.12,m['gap'],.116,T)
            panel('Mode button',(0,0,.015),3.758,11.228,1.861,1.545,m['night'],.159,T,steps=21)
        end()


def earpiece(s):
    group('Right ear' if s>0 else 'Left ear',(s*LEVEL*sin(A_TILT),0,LEVEL*cos(A_TILT)),
          Matrix.Rotation(s*A_TILT,3,'Y'))
    shell=sections('Formed aluminium',[shell_ring(s,*row) for row in SHELL],m['night'],reverse=s<0)
    ear_pad(s)
    vents(shell,s)
    if s>0:
        controls(shell)
    # Keep the walls from bending the specular normal at the cut edges.
    for mod in shell.modifiers:
        if mod.type=='BOOLEAN':
            faces=mod.object.data.polygons
            faces.foreach_set('use_smooth',[False]*len(faces))
    end()


def length_adjuster(s):
    # Polished stainless arm enters the sleeve at a very small angle.
    c=Vector((s*79.364,0,90.116))
    ax=Vector((-s*.032,0,1)).normalized()
    group('Suspension',c,frame(ax))
    shaft=[(.051,-2.558)]
    shaft.extend((2.553*sin(t),-2.553*cos(t)) for t in steps(.062,pi/2,13))
    shaft.extend([(2.553,11.359),(2.468,11.492)])
    lathe('Slide',zero,shaft,m['steelarm'],T,128,False)
    ring('Slide seal',(0,0,9.573),3.317,2.576,1.698,m['black'],T,.126)
    end()
    disc('Ball seat',(s*79.36,0,88.425),1.717,.81,m['black'],(s*.324,0,1))
    group('Ferrule',(s*79.024,0,100.983),frame((-s*.064,0,1)))
    ring('Sleeve lip',zero,5.216,3.16,2.861,m['steelarm'],T,.147)
    ring('Ferrule split',(0,0,1.362),5.176,3.16,.267,m['black'],T,.074)
    end()

from math import acos


def arch(phi,y,n):
    # Natural frame of an elliptical arc. N is measured along the normal
    # instead of world Z so the arms keep their gauge as they turn upward.
    rx,rz=79.137,89.37
    a,b=sin(phi),cos(phi)
    length=hypot(a*rz,b*rx)
    return (rx*a+n*rz*a/length,y,94.78+rz*b+n*rx*b/length)


def angle(z):
    return acos((z-94.78)/89.37)


def suspension():
    # Single welded control cage. The two inner semicircles start coincident
    # at a saddle above the arm and open into two round parallel rails.
    verts,polys,ix=[],[],{}
    def point(q):
        key=tuple(round(c,5) for c in q)
        if key not in ix:
            ix[key]=len(verts)
            verts.append(q)
        return ix[key]
    def bridge(a,b,flip):
        for v,w,x,y in zip(a,a[1:]+a[:1],b,b[1:]+b[:1]):
            face=list(dict.fromkeys((v,w,y,x)))
            if len(face)>2:
                polys.append(face[::-1] if flip else face)
    shoulder=[(102.335,5.228,.31,5.235),(102.39,5.236,.312,5.239),
              (102.67,5.245,.314,5.247),(106,5.245,.316,5.252),
              (114,5.238,.319,5.25),(125,5.219,.321,5.232),(134,5.209,.346,5.216),
              (139,5.208,.379,5.201),(142.22,5.222,.54,5.143),
              (143.68,5.321,.974,5.021),(145.301,6.012,2.588,4.721),
              (146.867,8.179,4.979,4.27),(148.13,10.872,7.211,4.039)]
    branches=[(150.16,13.702,10.279,3.583,0,0),
              (150.48,14.015,10.674,3.52,3.179,.127),
              (151.612,15.181,11.869,3.461,7.02,.352),
              (153.52,16.989,13.661,3.396,11.746,.712),
              (155.68,18.301,15.036,3.329,14.443,1.059),
              (158.4,19.047,15.857,3.255,15.687,1.35),
              (161.6,19.385,16.222,3.21,16.081,1.499),
              (165,19.599,16.428,3.171,16.303,pi/2)]
    # A regular axial sample across the crown avoids a crease on its axis.
    arc=steps(angle(165),0,28)[1:]
    for depth in (-1,1):
        for s in (-1,1):
            prev=None
            for j,(phi,lim,left,r,inner,beta) in enumerate(
                [(angle(z),l,v,r,0,0) for z,l,v,r in shoulder]+
                [(angle(z),l,v,r,u,t) for z,l,v,r,u,t in branches]+
                [(a,19.6+.561*cos(pi*.5*a/angle(165)),16.419+.568*cos(pi*.5*a/angle(165)),
                  3.169,16.298+.568*cos(pi*.5*a/angle(165)),pi/2) for a in arc]):
                half=[]
                for t in steps(0,1,5)[:-1]:
                    half.append((mix(inner,left,t),r,0))
                for t in steps(0,pi/2,8):
                    half.append((left+(lim-left)*sin(t),r*cos(t),0))
                section=half+[(y,-n,0) for y,n,_ in half[-2::-1]]
                outer=len(section)
                if j>=len(shoulder):
                    section+=[(inner-3.171*sin(t)*sin(beta),-r*cos(t),2.666*sin(t)*cos(beta))
                              for t in steps(0,pi,16)[1:-1]]
                # Roll the inside of the split underneath the stretched mesh.
                row=[]
                for y,n,offset in section:
                    a=phi-offset/84.17
                    tuck=2.732*exp(-((a-.853)/.119)**2-(y/11.563)**2)*(1-.124*n)
                    row.append(point(arch(s*a,depth*y,n-tuck)))
                if prev:
                    if j<=len(shoulder):
                        # Do not fill the saddle.
                        for k in range(outer-1):
                            loop=[prev[k],prev[k+1],row[k+1],row[k]]
                            polys.append(loop[::-1] if s*depth<0 else loop)
                    else:
                        bridge(prev,row,s*depth<0)
                else:
                    polys.append(row[::-1] if s*depth>0 else row)
                prev=row
    band=mesh('Bifurcated headband',verts,polys,m['band'])
    band.modifiers.new('Moulded continuity','SUBSURF').levels=2


def canopy():
    # Diamond net knitted between the rails, with open cells. Keep the
    # topology independent of the headband so it can be adjusted in Blender.
    nx,ny=113,24
    verts,faces=[],[]
    def yarn(x,y,h):
        v=y/ny*2-1
        a=angle(149.656+11.979*(1-sqrt(max(0,1-v*v))))
        u=2*x/nx-1
        q=abs(u*a)
        sag=(1-v*v)*(16.04-12.849*q*q-1.156*soft((q-.701)/.199))
        return arch(u*a,v*(14.902-.291*u*u),h-sag)
    # Each cell has a rounded ridge. Blend adjacent boundaries into a web.
    edge,hem={},{}
    def point(x,y,h):
        key=(round(x,4),round(y,4),h)
        if key not in edge:
            edge[key]=len(verts)
            verts.append(yarn(x,y,h))
        return edge[key]
    for j in range(2*ny+1):
        for i in range(j%2,2*nx+1,2):
            x,y=i/2,j/2
            if x==0 or x==nx or y==0 or y==ny:
                continue
            loops=[]
            for scale,ht in [(1,.074),(.813,.117),(.696,.076),(.656,0),(.692,-.098),(.815,-.142),(1,-.084)]:
                rim=[]
                for k in range(8):
                    t=k*pi/4
                    d=.5*scale/((abs(sin(t))+abs(cos(t))) if scale==1 else 1.304)
                    rim.append(point(x+cos(t)*d,y+sin(t)*d,ht))
                loops.append(rim)
            for a,b in zip(loops,loops[1:]):
                for k in range(8):
                    faces.append((a[k-1],a[k],b[k],b[k-1]))
            a,b=loops[-1],loops[0]
            for k in range(8):
                if (a[k],a[k-1]) in hem:
                    del hem[(a[k],a[k-1])]
                else:
                    hem[(a[k-1],a[k])]=(a[k-1],a[k],b[k],b[k-1])
    mesh('Open knitted canopy',verts,faces+list(hem.values()),m['wire'])


def model(key):
    finishes()
    for s in (-1,1):
        earpiece(s)
        length_adjuster(s)
    group('Canopy')
    suspension()
    canopy()
    end()
