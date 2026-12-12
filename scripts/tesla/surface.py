"""Editable quad patches. Coordinates are lateral, longitudinal, up in mm."""
from math import cos, sin, pi
from mathutils import Vector
import bpy


def mix(a, b, t):
    return a + (b-a)*t


def steps(a, b, n):
    return [mix(a, b, i/n) for i in range(n+1)]


def clamp(x):
    return min(1, max(0, x))


def fade(x):
    t = clamp(x)
    return t*t*(3-2*t)


def curve(keys, x):
    """Shape-preserving cubic Hermite interpolation through design sections."""
    if x <= keys[0][0]:
        return keys[0][1:]
    if x >= keys[-1][0]:
        return keys[-1][1:]
    i = next(j for j in range(len(keys)-1) if keys[j+1][0] >= x)
    l, a, b, r = [keys[j] for j in (max(i-1, 0), i, i+1, min(i+2, len(keys)-1))]
    h = b[0]-a[0]
    t = (x-a[0])/h

    def slope(u, v):
        return 2*u*v/(u+v) if u*v > 0 else 0

    def value(k):
        m = b[k]-a[k]
        p = slope(m, (a[k]-l[k])*h/(a[0]-l[0])) if i else m
        q = slope(m, (r[k]-b[k])*h/(r[0]-b[0])) if i+2 < len(keys) else m
        return mix(a[k], b[k], fade(t)) + t*(1-t)*((1-t)*p-t*q)
    return tuple(value(k) for k in range(1, len(a)))


class Studio:
    def __init__(self, spec):
        self.spec = spec
        self.scene = bpy.data.scenes.new(spec['id'])
        self.origin = Vector((0, spec['length']/2, 0))
        self.meshes = {}
        self.group = 'coachwork'
        self.materials = {}

    def finish(self, name, color, roughness, metal=0, glow=0, coat=0):
        mat = bpy.data.materials.new(name)
        mat.use_nodes = True
        shader = next(n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
        mat.diffuse_color = shader.inputs['Base Color'].default_value = (*color, 1.)
        shader.inputs['Metallic'].default_value = metal
        shader.inputs['Roughness'].default_value = roughness
        shader.inputs['Coat Weight'].default_value = coat
        shader.inputs['Coat Roughness'].default_value = .13
        if glow:
            shader.inputs['Emission Color'].default_value = (*color, 1.)
            shader.inputs['Emission Strength'].default_value = glow
        self.materials[name] = mat

    def patch(self, mat, rows, outward=None, smooth=True):
        verts, faces, shading = self.meshes.setdefault((self.group, mat), ([], [], []))
        n, start = len(rows[0]), len(verts)
        for row in rows:
            assert len(row) == n
            verts.extend(Vector(v) for v in row)
        flip = False
        if outward:
            mid = (len(rows)//2-1)*n + n//2-1 + start
            flip = (verts[mid+1]-verts[mid]).cross(verts[mid+n]-verts[mid]).dot(Vector(outward)) < 0
        for j in range(len(rows)-1):
            for k in range(n-1):
                a = start+j*n+k
                f = (a, a+1, a+n+1, a+n)
                faces.append(f[::-1] if flip else f)
                shading.append(smooth)

    def stroke(self, mat, points, radius, sides=6):
        path = [Vector(p) for p in points]
        rings = []
        u = Vector((0, 0, 1))
        for i, p in enumerate(path):
            t = (path[min(i+1, len(path)-1)] - path[max(0, i-1)]).normalized()
            if abs(t.dot(u)) > .99:
                u = Vector((1, 0, 0))
            v = t.cross(u).normalized()
            u = v.cross(t).normalized()
            rings.append([p + radius*(cos(a)*u + sin(a)*v) for a in steps(0, 2*pi, sides)])
        self.patch(mat, rings)

    def assemble(self):
        for (group, mat), (verts, faces, shading) in self.meshes.items():
            name = group + ' · ' + mat
            mesh = bpy.data.meshes.new(name)
            mesh.from_pydata([(p-self.origin)*.001 for p in verts], [], faces)
            mesh.polygons.foreach_set('use_smooth', shading)
            mesh.materials.append(self.materials[mat])
            mesh.update()
            obj = bpy.data.objects.new(name, mesh)
            self.scene.collection.objects.link(obj)
        return self.scene
