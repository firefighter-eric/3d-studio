"""Cut door reveals in the actual painted skin. Units are millimetres."""
from mathutils import Vector
from surface import clamp, curve


def split_doors(studio, first_face, sign, guides):
    # Longitudinal location at each height, including the bend at the
    # shoulder and the lower trailing radius around the rear wheelhouse.
    hinge, post, trailing = guides.values()
    verts, faces, smooth = studio.meshes['coachwork','Enamel']
    inset = Vector((-sign*5,0,0))
    half = 1.85
    edges = {}
    values = {}

    def distances(i):
        if i not in values:
            p = verts[i]
            bottom = 242+23*clamp((p.y-1430)/1630)
            values[i] = (p.y-curve(hinge,p.z)[0],p.y-curve(post,p.z)[0],
                         p.y-curve(trailing,p.z)[0],p.z-bottom)
        return values[i]

    def intersection(i,j,axis,level):
        key = min(i,j),max(i,j),axis,level
        if key not in edges:
            a,b = distances(i),distances(j)
            t = (level-a[axis])/(b[axis]-a[axis])
            k = len(verts)
            verts.append(verts[i].lerp(verts[j],t))
            values[k] = tuple(x+(y-x)*t for x,y in zip(a,b))
            edges[key] = k
        return edges[key]

    def partition(poly,axis,level):
        low, high = [], []
        for i,j in zip(poly[-1:]+poly[:-1],poly):
            a,b = distances(i)[axis],distances(j)[axis]
            if (a < level) != (b < level):
                k = intersection(i,j,axis,level)
                low.append(k)
                high.append(k)
            (low if b < level else high).append(j)
        return low,high

    def reveal(poly,axis):
        lower, rest = partition(poly,axis,-half)
        gap, upper = partition(rest,axis,half)
        if len(gap) >= 3:
            # Recessed dark seal and folded returns. The two door skins
            # have independent edges and do not span the opening.
            lining, polys, shades = studio.meshes.setdefault(('coachwork','Shutline'),([],[],[]))
            k = len(lining)
            lining.extend(verts[i]+inset for i in gap)
            polys.append(tuple(range(k,k+len(gap))))
            shades.append(False)
            for i,j in zip(gap[-1:]+gap[:-1],gap):
                a,b = distances(i)[axis], distances(j)[axis]
                if abs(abs(a)-half)<.001 and abs(a-b)<.001:
                    studio.patch('Shutline',[[verts[i],verts[i]+inset],[verts[j],verts[j]+inset]],
                                 smooth=False)
        return lower,upper

    keep = []
    for face in faces[first_face:]:
        p = verts[face[0]]
        if not 1250 < p.y < 3740 or p.z < 190 or p.z > 1090:
            keep.append(face)
            continue
        ds = [distances(i) for i in face]
        if all(min(d[k] for d in ds)>half or max(d[k] for d in ds)<-half for k in range(4)):
            keep.append(face)
            continue
        # Clip the bottom strip only between the two outer door edges.
        foot, upper = partition(face,3,-half)
        keep.append(foot)
        fore, middle = reveal(upper,0)
        doors, aft = reveal(middle,2)
        keep.extend([fore,aft])
        _, doors = reveal(doors,3)
        keep.extend(reveal(doors,1))
    faces[first_face:] = [tuple(f) for f in keep if len(f)>=3]
    smooth[first_face:] = [True]*(len(faces)-first_face)
