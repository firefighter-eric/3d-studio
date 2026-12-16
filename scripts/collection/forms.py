"""Small surface construction tools. All coordinates here are in millimetres."""
from math import exp, copysign, floor, hypot


def mix(a,b,t):
    return a + (b-a)*t


def bound(t):
    return max(0., min(1.,t))


def soft(t):
    u=bound(t)
    return u*u*(3-2*u)


def steps(a,b,n):
    return [mix(a,b,i/n) for i in range(n+1)]


def samples(keys,n):
    return [mix(a,b,i/n) for a,b in zip(keys,keys[1:]) for i in range(n)]+[keys[-1]]


def signed(v,e):
    return copysign(abs(v)**e,v)


def profile(table,x):
    """Shape-preserving Hermite interpolant over non-uniform control stations."""
    if x <= table[0][0]:
        return table[0][1:]
    if x >= table[-1][0]:
        return table[-1][1:]
    k=next(i for i in range(len(table)-1) if x<=table[i+1][0])
    a,b=table[k],table[k+1]
    h=b[0]-a[0]
    t=(x-a[0])/h
    def grad(j):
        if j==0 or j==len(table)-1:
            return b[col]-a[col]
        p,q,r=table[j-1:j+2]
        u,v=(q[col]-p[col])/(q[0]-p[0]),(r[col]-q[col])/(r[0]-q[0])
        return 2*h*u*v/(u+v) if u*v>0 else 0.
    return_values=[]
    for col in range(1,len(a)):
        return_values.append(mix(a[col],b[col],soft(t))+t*(1-t)*((1-t)*grad(k)-t*grad(k+1)))
    return tuple(return_values)


def quad(name,rows,material,normal=None,flip=False,smooth=True,uv=None):
    """Open tensor patch, with optional normal witness for mirrored panels."""
    n=len(rows[0])
    assert n>1 and len(rows)>1 and all(len(row)==n for row in rows)
    if normal:
        i,j=(len(rows)-1)//2,(n-1)//2
        pt=Vector(rows[i][j])
        flip=(Vector(rows[i][j+1])-pt).cross(Vector(rows[i+1][j])-pt).dot(Vector(normal))<0
    faces=[]
    for i in range(len(rows)-1):
        for j in range(n-1):
            a=i*n+j
            faces.append((a,a+1,a+n+1,a+n))
    return mesh(name,[v for row in rows for v in row],faces,material,smooth,uv=uv,flip=flip)


def cord(name,points,r,mat,sides=8,closed=False):
    """Rotation-minimising frame for a mould lip, tube or panel seam."""
    p=[Vector(v) for v in points]
    if closed and (p[0]-p[-1]).length<.00001:
        p.pop()
    u=Vector(T)
    rows=[]
    for j,c in enumerate(p):
        t=(p[(j+1)%len(p) if closed else min(j+1,len(p)-1)]-p[j-1 if closed else max(0,j-1)]).normalized()
        if abs(u.dot(t))>.995:
            u=Vector(R if abs(t.x)<.85 else B)
        v=t.cross(u).normalized()
        u=v.cross(t).normalized()
        rows.append([c+r*(cos(tau*i/sides)*u+sin(tau*i/sides)*v) for i in range(sides)])
    if closed:
        rows.append(rows[0])
    return sections(name,rows,mat,not closed)


def cushion(name,center,radii,mat,exponents=(.72,.72),lean=0,n=52,bands=26):
    x,y,z=center
    w,d,h=radii
    rows=[]
    for a in steps(-pi/2+.0005,pi/2-.0005,bands):
        k=signed(sin(a),exponents[0])
        v=cos(a)**exponents[0]
        rows.append([(x+w*v*signed(cos(t),exponents[1]),y+lean*k+d*v*signed(sin(t),exponents[1]),z+h*k)
                     for t in steps(0,tau,n)[:-1]])
    return sections(name,rows,mat)


def tinted(name,color,alpha,rough=.14,metal=.12):
    mat=paint(name,color,rough,metal,coat=.28)
    node=next(v for v in mat.node_tree.nodes if v.type=='BSDF_PRINCIPLED')
    node.inputs['Alpha'].default_value=alpha
    mat.diffuse_color=(*mat.diffuse_color[:3],alpha)
    mat.use_backface_culling=True
    return mat


def ribbon(name,path,width,depth,mat,axis,corner=0.32):
    """Rounded rectangular cross-section swept along a planar centre line."""
    path=[Vector(p) for p in path]
    rows=[]
    n=Vector(axis).normalized()
    cross=outline(width,depth,corner,4)
    for i,c in enumerate(path):
        t=path[min(i+1,len(path)-1)]-path[max(0,i-1)]
        side=n.cross(t).normalized()
        rows.append([c+side*u+n*v for u,v in cross])
    return sections(name,rows,mat)
