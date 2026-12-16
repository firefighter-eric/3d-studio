"""Handheld controls. Front along -Y, top along Z. Dimensions in mm."""


def handheld_finishes():
    m.update({
        'housing':paint('Graphite body','323539',.476,.078,.37),
        'button':paint('PBT key','34363a',.404,.116,.21,coat=.034),
        'buttonwall':paint('Key bezel','1a1c1e',.379,.094,.117),
        'bezel':paint('Display surround','090a0b',.155,.224,coat=.373),
        'display':paint('Display glass','0d1116',.124,.327,coat=.508),
        'gasket':paint('Elastomer seal','151717',.568,.04,.231),
        'ink':paint('Key legend','b8bec4',.469,.137),
        'print':paint('Imprint','181b20',.474,.124),
        'cap':paint('Stick rubber','292b2e',.577,.018,.311),
        'seat':paint('Joint collar','1f2125',.397,.165,.176),
        'vent':paint('Grille','1a1e22',.469,.186,.25),
        'pore':paint('Acoustic lining','070708',.74,.04,.352),
    })


def prism(name,points,depth,mat,edge=0,segments=4):
    """Closed profiled part extruded along local Z, with editable bevel."""
    if sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(points,points[1:]+points[:1]))<0:
        points=list(reversed(points))
    obj=sections(name,[[(x,y,z) for x,y in points] for z in [-depth/2,depth/2]],mat)
    if edge:
        bev=obj.modifiers.new('Machined edge','BEVEL')
        bev.width=edge*.001
        bev.segments=segments
        bev.harden_normals=True
        bev.limit_method='ANGLE'
        bev.angle_limit=.434
    return obj


def eased_contour(knots,n=12):
    """Straight tangents between fillets, in section coordinates."""
    path=[]
    for i,(x,y,reach) in enumerate(knots):
        p=Vector((x,y))
        a=Vector(knots[i-1][:2])-p
        b=Vector(knots[(i+1)%len(knots)][:2])-p
        a=a.normalized()*reach
        b=b.normalized()*reach
        for t in steps(0,1,n):
            v=p+a*(1-t)**2+b*t*t
            path.append((v.x,v.y))
    return path


def flatten_mouth(obj):
    # A Boolean on a broad planar face must not blend into the cut wall.
    for p in obj.data.polygons:
        if max(abs(d) for d in p.normal)>.99999:
            p.use_smooth=False


def headphone_jack(housing,at,axis=T):
    group('Audio connector',at,frame(axis))
    recess(housing,disc('Socket bore',(0,0,-2.7),2.201,6.44,m['gap'],T,.078,93))
    ring('Collar',(0,0,-.131),2.14,1.74,.31,m['seat'],T,.117,105)
    ring('Inner sleeve',(0,0,-2.73),1.97,1.766,5.23,m['black'],T,.078,96)
    for z in [-1.16,-2.81,-4.26]:
        ring('Pickup',(0,0,z),1.82,1.68,.191,m['alloy'],T,.052,62)
    disc('End',(0,0,-5.67),2.17,.38,m['gap'],T,.11)
    end()


def legend_power(at,r,mat):
    group('Power',at)
    cord('Arc',[(r*cos(t),r*sin(t),0) for t in steps(2.133,tau+.994,50)],r*.118,mat,9)
    panel('Stem',(0,r*.679,0),r*.23,r*.861,r*.113,.041,mat,.016,T,steps=5)
    end()


def cross_screw(at,axis,r=.92):
    group('Fastener',at,frame(axis))
    disc('Recess',zero,r+.223,.051,m['gap'],T,.02,61)
    ring('Seat',(0,0,.021),r+.177,r-.056,.064,m['buttonwall'],T,.029,60)
    disc('Head',(0,0,.021),r,.133,m['alloy'],T,.059,61)
    for a in [0,90]:
        panel('Drive',(0,0,.082),r*1.4,r*.275,.11,.034,m['gap'],.014,T,a,4,2)
    end()


def indicator(at,r,on=False):
    disc('Gasket',at,r+.133,.053,m['seat'],T,.026,57)
    disc('Light pipe',Vector(at)+Vector((0,0,.018)),r,.079,m['green' if on else 'glass'],T,.032,60)


def press_key(x,y,z,r,caption,ink,depth=1.56,letter=3.213,body='button'):
    group('Key '+caption,(x,y,z),frame(F))
    disc('Housing bore',zero,r+.485,.07,m['gap'],T,.032,118)
    ring('Seat',(0,0,.047),r+.46,r+.197,.154,m['print'],T,.074,121)
    # Spherical crown ending in a rolled edge, separate cylindrical skirt.
    lathe('Key',zero,[(r-.2,-.153),(r,-.079),(r,.38),(r,depth-.559),
          (r-.017,depth-.401),(r-.061,depth-.29),(r-.159,depth-.182),
          (r-.297,depth-.1),(r-.42,depth-.057),(r-.601,depth-.026),
          (r-.961,depth-.008),(.645*r,depth)],m[body],T,149,False)
    if caption:
        lettering(caption,(0,0,depth+.012),letter*.78,letter,m[ink],T)
    end()


def pad_arrow(x,y,z,a,w=2.86):
    group('Triangle',(x,y,z),frame(F,a))
    prism('Arrow',[(0,.526*w),(-.5*w,-.339*w),(.5*w,-.339*w)],.037,m['gap'],.016,2)
    end()


def stick_socket(x,y,z,r):
    group('Gimbal',(x,y,z),frame(F))
    disc('Bed',zero,r,.11,m['gap'],T,.047,161)
    ring('Bezel',(0,0,.05),r,r-.659,.64,m['seat'],T,.262,171)
    lathe('Dust skirt',zero,[(r-.61,-.04),(r-.88,.131),(r-1.12,.373),
        (r-1.7,1.112),(r-2.68,1.76),(r-3.71,1.97),(r-4.24,2.05)],m['gasket'],T,190,False)
    disc('Stem',(0,0,2.72),r*.438,3.57,m['seat'],T,.31,133)
    end()
