"""Exterior details for the Ronin assemblies. Coordinates and pitches in mm."""


def cinema_finish():
    m['coat']=paint('Ronin graphite','3a393e',.405,.31,.236)
    m['grip']=paint('Ronin overmould','414045',.58,.077,.69)
    m['motor']=paint('Black motor alloy','333237',.37,.39,.126)
    m['track']=paint('Black machined rail','49494d',.38,.34,.153)
    m['screw']=paint('Oxide steel','25252a',.27,.67)
    m['printed']=paint('White laser etch','d3d2d4',.41)
    m['orange']=paint('Safety orange','e45b34',.35,.14)


def bolt(at,axis=F,r=2.5,finish='screw'):
    group('Socket screw',at,frame(axis))
    disc('Mounting rim',(0,0,-.12),r*1.12,.34,m['gap'],T,.11,32)
    lathe('Pan head',zero,[(r,0),(r,.17*r),(.94*r,.25*r),(.74*r,.33*r),
                            (.48*r,.33*r),(.37*r,.31*r),(.37*r,0)],m[finish],T,32)
    disc('Hex socket',(0,0,r*.306),r*.48,.04,m['gap'],T,0,6)
    end()


def turn_knob(at,axis,r,h,accent=False,lands=56,finish='motor'):
    group('Turned knob',at,frame(axis))
    # Land width and the two shoulder fillets vary independently of the pitch.
    a=h/2
    profile=[(r-.84,-a),(r-.22,-a+.23),(r,-a+.64),(r,a-.59),
             (r-.25,a-.17),(r-.88,a),(r*.54,a),(r*.38,a-.26),(r*.37,a-.49)]
    step=min(.49,r*.041)
    flutes=[-step if j%4 in (1,2) else 0 for j in range(4*lands)]
    lathe('Radial grip',zero,profile,m[finish],T,lands*4,False,
          mod=[flutes if i in (2,3) else [0]*len(flutes) for i in range(len(profile))])
    disc('Knob centre',(0,0,a-.33),r*.4,.28,m['black'],T,.115,52)
    if accent:
        ring('Orange trim',(0,0,-a+.62),r+.19,r-1.14,.73,m['orange'],T,.137,92)
    end()


def scale_marks(at,axis,count,pitch=2,rotation=0,numbers=True):
    group('Engraved scale',at,frame(axis,rotation))
    span=pitch*count
    for j in range(count+1):
        x=j*pitch-span/2
        h=2.8 if j%5==0 else 1.32
        panel('Tick',(x,h*.5,0),.213,h,.084,.039,m['printed'],.016,T,steps=2,bevel=1)
        if not j%5 and numbers:
            lettering(str(j//5),(x,4.63,.018),1.25,1.83,m['printed'],T)
    panel('Datum',(0,0,0),span+.23,.19,.088,.04,m['grey'],.016,T,steps=3,bevel=1)
    end()


def bent_link(name, points, axis, width, height, radius, mat):
    """Sweep a rounded section along a planar link with a variable tangent."""
    normal=Vector(axis).normalized()
    coords=[Vector(point) for point in points]
    rows=[]
    for i,center in enumerate(coords):
        tangent=(coords[min(len(points)-1,i+1)]-coords[max(0,i-1)]).normalized()
        across=normal.cross(tangent).normalized()
        rows.append([center+x*across+y*normal for x,y in outline(width,height,radius,12)])
    return sections(name,rows,mat)


def side_switch(at,axis,label):
    group('Side button',at,frame(axis))
    panel('Button slot',zero,10.4,8.5,3.3,.87,m['gap'],.39,T)
    panel('Cap',(0,0,.49),9.39,7.75,3.19,1.21,m['motor'],.58,T)
    lettering(label,(0,0,1.15),4.42,2.8,m['printed'],T)
    end()
