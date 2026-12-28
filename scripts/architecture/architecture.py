"""Reusable, metre-scale construction tools. local X right, -Y front, Z up."""
from math import atan2, acos, asin, radians, degrees, hypot, exp, floor, ceil

finishes.update({
    "limestone": ("d6cab4",.04,.65), "precast": ("c5c1b9",.03,.68),
    "cladding": ("dcdddd",.35,.4), "soffit": ("979996",.27,.44),
    "coping": ("eeeae2",.24,.36), "gasket": ("181d20",.34,.42),
    "vision": ("345060",.68,.19), "spandrel": ("1c2b38",.53,.25),
    "warm-glass": ("574e45",.63,.27), "balustrade": ("91b0b9",.37,.15),
    "zinc": ("666a70",.64,.36), "flashing": ("95999c",.69,.35),
    "anodised": ("aeb4b4",.72,.29), "chrome": ("d1ceca",.92,.19),
    "reveal": ("373836",.16,.57), "tarmac": ("555653",.01,.84),
    "granite": ("b8b5ad",.06,.61), "paving": ("dedbd1",.01,.72),
    "brass-trim": ("b4925a",.7,.31), "oak": ("bd9068",.03,.59),
    "bark": ("514332",0,.92), "cedar": ("726046",0,.87),
    "foliage0": ("384732",0,.89), "foliage1": ("536235",0,.85),
    "foliage2": ("728244",0,.83), "foliage3": ("738152",0,.89),
    "foliage4": ("96a35e",0,.79), "foliage5": ("5c724e",0,.84),
    "turf": ("83964e",0,.92), "understory": ("626c3b",0,.91),
    "water": ("325355",.38,.15), "drain": ("373d3d",.6,.43),
    "led": ("fff2cb",.05,.38),
})

def paint(name, color, metal=.1, rough=.55, alpha=1, light=0):
    finishes[name]=(color,metal,rough)
    m=material(name)
    bs=next(n for n in m.node_tree.nodes if n.type=="BSDF_PRINCIPLED")
    if alpha<1:
        bs.inputs["Alpha"].default_value=alpha
        m.surface_render_method="BLENDED"
        m.diffuse_color=tuple(m.diffuse_color[:3])+(alpha,)
    if light:
        bs.inputs["Emission Color"].default_value=bs.inputs["Base Color"].default_value
        bs.inputs["Emission Strength"].default_value=light
    return m

def repeat(src,parent,at=origin,az=0,scale=1,name=None):
    """Single linked assembly instance, sharing its mesh in the source and GLB."""
    obj=node(name or src["part"],parent,at,az,src.data)
    obj.scale=(scale,)*3 if isinstance(scale,(float,int)) else scale
    return obj

def solid(s,key,verts,smooth=False):
    n=len(s["v"])
    s["v"].extend(verts)
    face(s,key,list(range(n,n+len(verts))),smooth)

def prism(s,key,xy,z1,z2):
    # Counterclockwise horizontal footprint.
    loft(s,key,[[(x,y,z) for x,y in xy] for z in (z1,z2)],smooth=False,caps=True)

def rect(s,key,x1,y1,z1,x2,y2,z2,b=0):
    box(s,key,((x1+x2)/2,(y1+y2)/2,(z1+z2)/2),(x2-x1,y2-y1,z2-z1),bevel=b)

def beam(s,key,a,b,w,h=None,up=(0,0,1)):
    # Rectangular section, width perpendicular to the reference up vector.
    a,b=Vector(a),Vector(b)
    v=b-a
    if v.length<.000001: return
    u=v.cross(Vector(up))
    if u.length<.000001: u=v.orthogonal()
    u.normalize()
    n=v.cross(u).normalized()
    u*=w/2
    n*=(h or w)/2
    loft(s,key,[[tuple(c+i*u+j*n) for i,j in ((1,1),(-1,1),(-1,-1),(1,-1))] for c in (a,b)],smooth=False,caps=True)

def taper(s,key,points,w1,w2=None,n=10):
    tube(s,key,points,[w1+((w2 if w2 is not None else w1)-w1)*i/(len(points)-1) for i in range(len(points))],n)

def annulus(s,key,ri,ro,z1,z2,n=192,arc=None):
    section(s,[key]*4,[(ri,z1),(ro,z1),(ro,z2),(ri,z2)],n,arc)

def section(s,keys,rz,n,arc=None):
    # Revolve a counterclockwise section. Split the normals along folds only.
    for j,(r,z) in enumerate(rz):
        q=rz[(j+1)%len(rz)]
        turn(s,keys[j%len(keys)],[(r,z),q],n,arc=arc,smooth=True)
    if arc:
        for a,d in zip(arc,(1,-1)):
            solid(s,keys[0],[radial(a,r,z) for r,z in rz[::d]])

def ribbon(s,key,points,w,z,thickness=.015):
    rows=[]
    for i,p in enumerate(points):
        prev=points[max(i-1,0)]
        nex=points[min(i+1,len(points)-1)]
        a=atan2(nex[1]-prev[1],nex[0]-prev[0])
        u,v=-sin(a)*w/2,cos(a)*w/2
        rows.append([(p[0]+u*k,p[1]+v*k,h) for k,h in ((1,z-thickness),(1,z),(-1,z),(-1,z-thickness))])
    loft(s,key,rows,smooth=False,caps=True)

def curve(ctrl,steps=10):
    """Open Catmull-Rom interpolation for paths and sampled structure."""
    data=[ctrl[0]]+list(ctrl)+[ctrl[-1]]
    def interp(a,b,c,d,t):
        return b+t*.5*((c-a)+t*((2*a-5*b+4*c-d)+t*(3*(b-c)+d-a)))
    path=[]
    for i in range(len(ctrl)-1):
        for j in range(steps):
            path.append(tuple(interp(a,b,c,d,j/steps) for a,b,c,d in zip(*data[i:i+4])))
    return path+[ctrl[-1]]

def oval(s,key,p,radii,n=20,m=10,distortion=0):
    x,y,z=p
    rx,ry,rz=radii
    rings=[[(x,y,z-rz)]]
    for j in range(1,m):
        b=j*pi/m
        ringrow=[]
        for i in range(n):
            a=i*tau/n
            f=sin(b)*(1+distortion*(sin(a*3+2*b+x)*.53+sin(a*7-3*b+y)*.47))
            ringrow.append((x+rx*f*cos(a),y+ry*f*sin(a),z-rz*cos(b)))
        rings.append(ringrow)
    loft(s,key,rings+[[(x,y,z+rz)]],smooth=distortion==0)

# Deterministic, independent streams. Avoid reliance on Python's random state
# in the user's running Blender process.
def sample(r,lo=0,hi=1):
    r[0]=(r[0]*48271)%2147483647
    return lo+(hi-lo)*r[0]/2147483647

def crown(s,center,radii,colour,stream):
    # A broken outline with leaf fans at varying inclinations. Alternate sunlit
    # and shaded clusters rather than duplicating a sphere across the canopy.
    x,y,z=center
    rx,ry,rz=radii
    rows=[[(x,y,z-.86*rz)]]
    n=9
    for j in range(4):
        b=(j+.9)*pi/5
        row=[]
        for i in range(n):
            a=(i+.36*(j%2)+sample(stream,-.18,.18))*tau/n
            k=sample(stream,.59,1.29)*sin(b)
            row.append((x+k*rx*cos(a),y+k*ry*sin(a),z+rz*(-cos(b)+sample(stream,-.31,.31))))
        rows.append(row)
    rows.append([(x,y,z+rz)])
    for j in range(5):
        tint=min(5,max(0,colour+(1 if j==4 else -1 if j==0 else 0)))
        loft(s,"foliage"+str(tint),rows[j:j+2],smooth=False)
    for j in range(14):
        a=j*2.4
        v=sample(stream,-.66,.93)
        b=sqrt(1-v*v)
        dx,dy=cos(a),sin(a)
        p=(x+rx*.96*b*dx,y+ry*.96*b*dy,z+rz*v)
        w=sample(stream,.16,.43)*rx
        u=sample(stream,.16,.65)*rz
        solid(s,"foliage"+str(min(5,max(0,colour+(j%3-1)))),[
            (p[0]+w*dy,p[1]-w*dx,p[2]-.25*u),
            (p[0]+u*dx,p[1]+u*dy,p[2]+.31*u),
            (p[0]-w*dy,p[1]+w*dx,p[2]),
            (p[0]-.17*w*dx,p[1]-.17*w*dy,p[2]+u)])

def tree_mesh(seed,slim=False):
    """A branched tree of unit height. Linked crowns vary in silhouette and colour."""
    stream=[seed+138]
    def rand(lo=0,hi=1): return sample(stream,lo,hi)
    s=skin()
    h=.73 if slim else .56
    base=(rand(-.025,.025),rand(-.025,.025),h)
    taper(s,"bark",[(0,0,0),(.008,-.008,.18),(.01,.013,.31),base,(.01,0,.86)],.026,.006,7)
    for k in range(11):
        a=k*2.39996+seed
        r=rand(.085,.17) if slim else rand(.14,.30)
        z=.41+.047*k
        r*=1-.48*(z-.5)
        p=(cos(a)*r,sin(a)*r,z)
        taper(s,"cedar",[(.005,.01,z-.205),(p[0]*.57,p[1]*.57,z-.115),p],.012,.004,5)
        for j in range(3):
            q=a+j*tau/3
            w=rand(.073,.131)*(.7 if slim else 1)
            t=(p[0]+.75*w*cos(q),p[1]+.75*w*sin(q),p[2]+rand(-.07,.081))
            col=min(5,(seed%3)+int(rand(0,2) if z<.56 else rand(.4,3.01)))
            crown(s,t,(w*1.19,w*1.13,w*rand(1.05,1.54)),col,stream)
    crown(s,(.01,.01,.88),(.14,.135,.12),2+seed%3,stream)
    return s

def grove(parent,entries,variants=6):
    samples={}
    for i,(x,y,z,h,a,slim) in enumerate(entries):
        k=(i%variants,slim)
        if k not in samples:
            obj=finish(tree_mesh(i%variants+18,slim),"cypress" if slim else "oak-tree",parent,(x,y,z),a)
            obj.scale=(h,h,h)
            samples[k]=obj
        else:
            repeat(samples[k],parent,(x,y,z),a,h)

def checker(s,key,outline):
    # Explicit triangles avoid shading discontinuities on twisted surfaces.
    a,b,c,d=outline
    solid(s,key,(a,b,c))
    solid(s,key,(c,d,a))


def masonry_surface(name, selected, style="lime", period=5., n=512, seed=14):
    """Original, tileable metre-scale grain and relief for selected materials.

    Run after the last geometry pass. The projections use local mesh axes so
    linked wall panels share both images. The caller supplies the normal
    strengths separately, e.g. stronger on stone than painted plaster.
    """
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

    st=field(5,5)
    fleck=field(139,129)
    grain=field(n,n)
    pattern=field(39,32)
    ripple=field(41,134)
    broad=field(21,12)
    drip=field(74,5)
    rows=23
    seams=[(int(sample(stream,8,17)),sample(stream)) for j in range(rows)]
    colour=[]
    heights=[]
    for i in range(n*n):
        u,v=(i%n)/n,(i//n)/n
        a,b,c=grain[i],fleck[i],pattern[i]
        patina=st[i]*.036+c*.027+broad[i]*.019
        tone=.903+patina+a*.03+b*.026
        h=a*.044+b*.168+c*.43
        if style=="lime":
            course=v*rows+broad[i]*.067+b*.029
            y=course%1
            count,shift=seams[floor(course)%rows]
            x=(u*count+shift+.021*b)%1
            grout=exp(-((min(y,1-y)/.062)**2))+exp(-((min(x,1-x)/.035)**2))
            grout*=min(1,max(0,.81+.53*c))
            h+=ripple[i]*.122+drip[i]*.054-.46*grout
            tone-=.058*grout+.04*abs(drip[i])
        elif style=="ashlar":
            pores=max(0,-a-b*.4-1.1)
            tone+=broad[i]*.036-.078*pores
            h+=ripple[i]*.17-.22*pores
        elif style=="timber":
            # Periodic meandering grain and narrow checks. Long grain runs
            # along V. Low-frequency drift prevents perfectly straight streaks.
            u0=63*u+.15*st[i]+.14*drip[i]+.052*c+.013*b
            growth=cos(tau*u0)
            split=exp(-31*(growth+1)**2)*max(0.,drip[i]-.27)
            wear=max(0.,broad[i]*.62+.41*c+a*.106-.384)
            h=.07*a+.085*b+.08*c+.13*growth-.79*split+.084*drip[i]
            tone=.85+.043*a+.031*c+.091*drip[i]+.062*growth-.231*split+.161*wear
        elif style=="polished":
            vein=broad[i]+.4*c+.17*b+sin(tau*(u-3*v))*.75
            tone=.955+.42*patina-.105*exp(-34*vein**2)-.079*exp(-3*vein**2)+a*.015
            h*=.22
        elif style=="rock":
            tone+=c*.045+broad[i]*.067
            h+=broad[i]*1.65+ripple[i]*.36
        else:
            raise ValueError(style)
        t=max(0,min(1,tone))
        colour.extend((t,t,t,1.))
        heights.append(h)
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
            if style=="timber":
                # Align the grain with the longest projected edge of a
                # timber face. Keep the face orientation stable at mitres.
                p=f.vertices
                du=max(xyz[j][u] for j in p)-min(xyz[j][u] for j in p)
                dv=max(xyz[j][v] for j in p)-min(xyz[j][v] for j in p)
                if du>dv:u,v=v,u
            first=f.loop_start
            for k,j in enumerate(f.vertices):
                st[2*(first+k)]=xyz[j][u]/period
                st[2*(first+k)+1]=xyz[j][v]/period
        uv.data.foreach_set("uv",st)
        mesh.update()
