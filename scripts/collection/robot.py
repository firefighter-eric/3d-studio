"""Robot exterior surfaces. Millimetres, vertically lofted body stations."""


def path_section(values,a,pad=0):
    x,y,w,d,p=values
    u,v=sin(a),-cos(a)
    k=(abs(u)**p+abs(v)**p)**(-1/p)
    return x+(w+pad)*u*k,y+(d+pad)*v*k


def on_part(table,z,a,pad=0):
    return (*path_section(profile(table,z),a,pad),z)


def fairing(name,table,mat,n=96,mul=5):
    rows=[]
    for z in samples([k[0] for k in table],mul):
        values=profile(table,z)
        rows.append([(*path_section(values,a),z) for a in steps(0,tau,n)[:-1]])
    return sections(name,rows,mat)


def trim(obj,gauge,roll):
    if gauge:
        shell=obj.modifiers.new('Panel return','SOLIDIFY')
        shell.offset=-1
        shell.thickness=.001*gauge
        shell.use_rim=True
    if roll:
        bevel=obj.modifiers.new('Radius','BEVEL')
        bevel.limit_method='ANGLE'
        bevel.angle_limit=radians(48)
        bevel.width=.001*roll
        bevel.segments=3
    return obj


def mantle(name,rows,mat,gauge=1.8,roll=.49,wrap=False):
    if wrap:
        obj=sections(name,rows,mat,caps=False)
    else:
        obj=quad(name,rows,mat)
    return trim(obj,gauge,roll)


def axle(name,a,b,r,mat,edge=.39,n=72):
    a,b=Vector(a),Vector(b)
    axis=(b-a).normalized()
    return disc(name,(a+b)*.5,r,(b-a).length,mat,axis,edge,n)


def bolt(at,axis,r,material=None,recessed=True):
    p=Vector(at)
    n=Vector(axis).normalized()
    if recessed:
        disc('Socket seat',p,r*1.289,.178*r,m['gap'],n,.068*r,24)
    ring('Socket head',p+n*(.141*r),r,r*.457,.498*r,
         material or m['edge'],n,.093*r,28)
    disc('Hex recess',p+n*(.244*r),r*.511,.116*r,m['gap'],n,.032,6)


def sliding_link(a,b,r,body,sleeve,conrod,start=.116,stop=.675):
    a,b=Vector(a),Vector(b)
    vec=b-a
    axle('Polished rod',a,b,r*.326,conrod)
    axle('Casing',a+start*vec,a+stop*vec,r,body,r*.119,80)
    for u in (start+.019,stop-.022):
        axle('Retaining collar',a+(u-.022)*vec,a+(u+.022)*vec,1.035*r,sleeve,.71)
    axle('Rod seal',a+(stop-.028)*vec,a+(stop+.043)*vec,r*.766,sleeve,.8)


def mirrored(group_name,side):
    group(group_name+(' R' if side==1 else ' L'),rotation=Matrix.Diagonal((side,1,1)))


def finish_side(side):
    if side<0:
        for obj in bench['collection'].all_objects:
            if obj.type=='MESH':
                obj.data.flip_normals()
    end()
