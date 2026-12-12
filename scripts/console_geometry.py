"""Editable millimetre-scale sections shared by the console builders."""
from math import cos, sin, pi, radians
import bpy
import bmesh
from mathutils import Vector

def finish(name, rgb, rough, metal=0, glow=0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    shader = next(n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    rgba = (*rgb, 1.)
    mat.diffuse_color = shader.inputs['Base Color'].default_value = rgba
    shader.inputs['Metallic'].default_value = metal
    shader.inputs['Roughness'].default_value = rough
    if glow:
        shader.inputs['Emission Color'].default_value = rgba
        shader.inputs['Emission Strength'].default_value = glow
    return mat


objects = {}


# All parts are closed sections. Keep design surfaces and non-destructive edge
# bevels in the .blend, evaluating modifiers only on the delivery mesh.
class Part:
    def __init__(self):
        self.verts = []
        self.faces = []

    def loft(self, rings, loop=False):
        start = len(self.verts)
        n = len(rings[0])
        for row in rings:
            assert len(row) == n
            self.verts.extend(row)
        for j in range(len(rings) if loop else len(rings) - 1):
            a, b = start + j*n, start + ((j+1) % len(rings))*n
            for i in range(n):
                k = (i+1) % n
                self.faces.append((a+i, a+k, b+k, b+i))
        if not loop:
            end = start + (len(rings)-1)*n
            self.faces.extend([list(range(start, start+n))[::-1], list(range(end, end+n))])
        return self

    def box(self, x, y, z, w, d, h):
        return self.loft([[(x+i*w/2, y+j*d/2, z+k*h/2)
                           for i, j in [(-1,-1), (1,-1), (1,1), (-1,1)]] for k in (-1,1)])

    def face(self, x, y, z, path, depth):
        return self.loft([[(x+u, b, z+v) for u,v in path] for b in (y, y+depth)])

    def build(self, name, mat, bevel=0, segments=3):
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata([(x/1000, y/1000, z/1000) for x,y,z in self.verts], [], self.faces)
        mesh.update()
        bm = bmesh.new()
        bm.from_mesh(mesh)
        bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
        assert all(e.is_manifold for e in bm.edges), name
        for f in bm.faces:
            f.smooth = True
        for e in bm.edges:
            e.smooth = e.calc_face_angle() < radians(32)
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new(name, mesh)
        bpy.context.scene.collection.objects.link(obj)
        objects[name] = obj
        if mat:
            mesh.materials.append(mat)
        if bevel:
            mod = obj.modifiers.new('Moulded radius', 'BEVEL')
            mod.width = bevel / 1000
            mod.segments = segments
            mod.angle_limit = radians(32)
            mod.harden_normals = True
            mod.use_clamp_overlap = False
        return obj


def cut(obj, tool, liner=None):
    cutter = tool.build('Cut · ' + obj.name, None)
    cutter.hide_render = True
    cutter.hide_set(True)
    cutter.display_type = 'WIRE'
    mod = obj.modifiers.new('Machined apertures', 'BOOLEAN')
    mod.operation = 'DIFFERENCE'
    mod.solver = 'EXACT'
    mod.object = cutter
    if liner is None:
        obj.modifiers.move(len(obj.modifiers)-1, 0)
    else:
        # Dark walls of the cut-out remain legible at oblique angles.
        cutter.data.materials.append(liner)
        obj.data.materials.append(liner)
        mod.material_mode = 'TRANSFER'


def rounded(w, h, r, steps=6):
    return [(i*(w/2-r)+r*cos(a), j*(h/2-r)+r*sin(a))
            for k,(i,j) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)])
            for s in range(steps+1) for a in [(k+s/steps)*pi/2]]


def circle(r, steps=32):
    return [(r*cos(2*pi*i/steps), r*sin(2*pi*i/steps)) for i in range(steps)]


def export(out, model_id):
    # Preserve native, editable quad surfaces and hidden cutting tools for revision.
    for area in bpy.context.screen.areas:
        if area.type == 'VIEW_3D':
            space = area.spaces.active
            space.region_3d.view_distance = .69
            space.region_3d.view_location = (0,0,.2)
            space.region_3d.view_rotation = Vector((.54,1,-.22)).to_track_quat('-Z','Y')
            space.shading.color_type = 'MATERIAL'
            space.overlay.show_overlays = False
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/f'{model_id}.blend'))
    bpy.ops.export_scene.gltf(filepath=str(out/f'{model_id}.glb'),export_format='GLB',
                              use_renderable=True, export_apply=True, export_yup=True)
