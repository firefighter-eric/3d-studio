"""Photographic hardware in millimetres. The exposed side of the bayonet
faces -Y on the body and +Y on a loose lens. Sight line passes through
the centre of each registration face, independent of the tripod socket.
"""


def photographic_finishes(sensor='Sensor coating'):
    m.update({
        'mag':paint('Hammered magnesium','29292c',.448,.237,.49),
        'grip':paint('Grip rubber','212124',.509,.026,1.25,'grip'),
        'paint':paint('Enamel','191b1d',.31,.235,.15,coat=.103),
        'silver':paint('Mount ring','dcdbd7',.276,.83,.058),
        'contact':paint('Pogo pin','ffc44f',.202,.79),
        'hard':paint('Black polycarbonate','1b1c1f',.39,.081,.13),
        'flat':paint('Light baffle','0a0a0c',.798,.05),
        'ink':paint('White fill','e7e7e4',.49,.012),
        'pad':paint('Button rubber','27282a',.335,.12,.165),
        'finder':paint('Viewfinder glass','162727',.107,.423,glow=.26,coat=.72),
        'sensor':paint(sensor,'152368',.138,.212,display='filter',glow=.51,coat=.43),
        'display':paint('LCD panel','29282f',.208,.23,glow=.38,coat=.61),
        'border':paint('LCD mask','07080b',.194,.245,coat=.45),
        'dot':paint('Indicator red','e93627',.38,.225),
        'guide':paint('Indicator cyan','30b5d9',.36,.118),
        'strap':paint('Lug stainless','d8d7d6',.28,.84),
    })


def screw(at,axis,r=1.03,bright=False,rotation=0):
    group('Countersunk fastener',at,frame(axis,rotation))
    mat=m['steel' if bright else 'hard']
    disc('Seat',zero,r*1.17,.155,m['edge' if bright else 'gap'],T,.045,42)
    disc('Head',(0,0,.076),r,.21,mat,T,.076,42)
    for a in [0,90]:
        panel('Drive',(0,0,.182),r*1.34,r*.30,.064,.017,m['alloy' if bright else 'gap'],.005,T,a,4,2)
    end()


def knurl(at,axis,r,h,teeth,finish='paint',diamonds=0,relief=.19):
    """Turned rim with distinct cut ridges or crossed diamond peaks."""
    group('Knurled edge',at,frame(axis))
    if not diamonds:
        rows=[]
        for z,d in [(-h/2,0),(-h/2+.086,.78),(-h/2+.161,1),(h/2-.161,1),(h/2-.086,.78),(h/2,0)]:
            band=[]
            for j in range(teeth):
                for t,v in [(0,0),(.162,.19),(.391,.94),(.57,1),(.84,.14)]:
                    a=tau*(j+t)/teeth
                    rr=r-relief*(1-d*v)
                    band.append((rr*cos(a),rr*sin(a),z))
            rows.append(band)
        sections('Fine ribs',rows,m[finish])
    else:
        disc('Blank',zero,r-relief,h,m[finish],T,.107,teeth*2)
        verts=[]
        faces=[]
        for i in range(diamonds*2-1):
            for j in range(teeth):
                k=len(verts)
                for u,v,d in [(0,0,0),(.5,.5,0),(0,1,0),(-.5,.5,0),
                              (0,.14,.8),(.36,.5,.8),(0,.86,.8),(-.36,.5,.8),(0,.5,1)]:
                    a=tau*(j+u+(i%2)*.5)/teeth
                    radius=r-relief*(1.07-1.07*d)
                    verts.append((radius*cos(a),radius*sin(a),h*((.5*i+v)/diamonds-.5)))
                for v in range(4):
                    u=(v+1)%4
                    faces.extend([(k+v,k+u,k+4+u,k+4+v),(k+4+v,k+4+u,k+8)])
        mesh('Diamond cut',verts,faces,m[finish],False)
    end()


def arc_band(name,at,axis,r,inside,depth,a0,a1,material,bevel=.1):
    group(name,at,frame(axis))
    p=[]
    for angle in steps(radians(a0),radians(a1),max(12,int((a1-a0)*1.38))):
        p.append([(rho*cos(angle),rho*sin(angle),z) for rho,z in [
            (inside+bevel,-depth/2),(inside,-depth/2+bevel),(inside,depth/2-bevel),
            (inside+bevel,depth/2),(r-bevel,depth/2),(r,depth/2-bevel),
            (r,-depth/2+bevel),(r-bevel,-depth/2)]])
    sections('Milled lip',p,material)
    end()


def hotshoe(at,w=19,h=4):
    group('Accessory shoe',at)
    panel('Saddle',(0,0,.8),w+3,24,1.2,1.6,m['mag'],.35,T)
    panel('Floor',(0,-.65,1.65),w,20,.86,1.17,m['paint'],.32,T)
    for s in (-1,1):
        panel('Rail',(s*(w/2-.55),-.2,h*.52),1.31,21,.51,h*.89,m['alloy'],.19,T)
        panel('Top flange',(s*(w/2-1.6),-.7,h-.33),3.4,19,.47,.64,m['paint'],.19,T)
        panel('Witness',(s*(w/2-2.6),-.7,h-.46),.38,17,.11,.55,m['edge'],.09,T)
    panel('Front stop',(0,-10,h*.5),w,3,.45,h,m['hard'],.21,T)
    panel('Contact recess',(0,-6,2.26),w-5,4,.31,.18,m['gap'],.07,T)
    for i in range(17):
        panel('Shoe terminal',((i-8)*.7,-6.14,2.374),.32,2.43,.086,.09,m['contact'],.03,T,steps=4,bevel=2)
    disc('X sync',(0,2.1,2.27),2.21,.19,m['strap'],T,.07,62)
    for x in (-5,5):
        disc('Pilot',(x,6.29,2.25),.91,.1,m['gap'],T,.03,33)
    end()


def strap_lug(at,axis,r,angle=0):
    group('Strap lug',at,frame(axis,angle))
    disc('Flange',zero,r+.77,1.45,m['alloy'],T,.33,67)
    ring('Swivel',(0,0,1.1),r,r*.529,2.1,m['strap'],T,.31,74)
    disc('Bore',(0,0,1),r*.516,1,m['gap'],T,.11,44)
    end()


def optical_stack(cx,cz,front,width,height,finish='sensor'):
    group('Imaging plane',(cx,front,cz))
    panel('Blackout guard',(0,.31,0),width+4,height+4,.69,1.24,m['gap'],.37,F)
    panel('Filter edge',(0,-.33,0),width+.44,height+.44,.33,.27,m['edge'],.082,F)
    face('Optical filter',(0,-.49,0),width,height,.176,m[finish],F)
    end()


def canon_mark(at,width,axis=F,roll=0,radius=0):
    """Outline strokes, in the local tangent plane or on a round barrel."""
    group('Canon',at,frame(axis,roll))
    def pt(x,y):
        u,v=(x-12.55)*width/25.1,y*width/25.1
        if radius:
            return (radius*sin(u/radius),v,radius*(cos(u/radius)-1)+.037)
        return (u,v,.033)
    def swash(x,y,rx,ry,a,b,ix,iy,shift=0,slant=0):
        rows=[]
        for t in steps(radians(a),radians(b),65):
            rows.append([pt(x+rx*cos(t),y+ry*sin(t)),pt(x+shift+ix*cos(t)+slant*sin(t),y+iy*sin(t))])
        quad('Stroke',rows,m['ink'],T)
    def slab(verts):
        mesh('Stem',[Vector(pt(x,y))+Vector((0,0,.017)) for x,y in verts],[tuple(range(len(verts)))],m['ink'],False)
    swash(3.04,0,3.04,2.42,42,337,1.84,2,.51)
    slab([(3.23,.12),(5.83,.97),(5.29,1.68),(4.79,1.41)])
    swash(8.46,-.33,2.02,1.67,-8,148,1.29,1.34,-.48)
    swash(8.04,-1.13,1.85,1.27,36,323,.79,1.01,.41,.22)
    slab([(9.04,-2.31),(10.51,-2.31),(10.51,-.21),(9.01,-.11)])
    for x in [10.92,20.67]:
        slab([(x,-2.3),(x+1.54,-2.3),(x+1.54,1.28),(x-.32,.83),(x,.51)])
        swash(x+2.75,-.2,1.66,1.49,0,164,.79,.89,-.64)
        slab([(x+2.89,-2.3),(x+4.41,-2.3),(x+4.41,-.18),(x+2.89,-.18)])
    swash(18.01,-.53,2.31,1.91,0,360,.82,1.59,0,-.57)
    end()
