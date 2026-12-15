"""Millimetre hard-surface tools for isolated Blender product scenes.
Right is X, up is Z and the viewer looks from -Y. Each panel's local +Z
points outwards. No operators, no use of the active selection or file.
"""
from math import cos, sin, radians, pi, tau, sqrt, atan2

import bpy
from mathutils import Matrix, Vector

F, B = (0, -1, 0), (0, 1, 0)
R, L = (1, 0, 0), (-1, 0, 0)
T, D = (0, 0, 1), (0, 0, -1)
zero = (0, 0, 0)


def frame(axis, roll=0):
    """Orient local XY as a face viewed from outside, with no mirrored labels."""
    n = Vector(axis).normalized()
    u = Vector(T).cross(n) if abs(n.z) < .9999 else Vector(R)
    u.normalize()
    return Matrix((u, n.cross(u), n)).transposed() @ Matrix.Rotation(radians(roll), 3, 'Z')


def srgb(color):
    def channel(c):
        c /= 255
        return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
    return (*(channel(v) for v in bytes.fromhex(color.lstrip('#'))), 1.0)


def outline(w, h, r, steps=14):
    """Counterclockwise rounded rectangle. Keep the same vertex order across sections."""
    r = min(r, w / 2 - .0001, h / 2 - .0001)
    return [(sx * (w / 2 - r) + r * cos(t), sy * (h / 2 - r) + r * sin(t))
            for j, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))
            for k in range(steps + 1) for t in [(j + k / steps) * pi / 2]]


def strips(rows, count, loop=False):
    return [(a + j, a + k, b + k, b + j)
            for i in range(rows if loop else rows - 1)
            for a, b in [(i * count, ((i + 1) % rows) * count)]
            for j in range(count) for k in [(j + 1) % count]]


def easing(steps):
    return [(sin(i * pi / (2 * steps)), cos(i * pi / (2 * steps))) for i in range(steps + 1)]



bench = {}
m = {}


def init(scene, output):
    bench.clear()
    bench.update(scene=scene, output=output, origin=Vector(zero), basis=Matrix.Identity(3),
                 collection=scene.collection, textures={}, grain={}, groups=[])
    m.clear()


def group(label, at=zero, rotation=None):
    bench['groups'].append((bench['origin'], bench['basis'], bench['collection']))
    bench['origin'] = bench['origin'] + bench['basis'] @ Vector(at)
    if rotation is not None:
        bench['basis'] = bench['basis'] @ rotation
    col = bpy.data.collections.new(label)
    bench['collection'].children.link(col)
    bench['collection'] = col


def end():
    bench['origin'], bench['basis'], bench['collection'] = bench['groups'].pop()


def paint(name, color, rough=.4, metal=0, grain=0, display=None, glow=0, coat=0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = next(n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    inputs = bsdf.inputs
    mat.diffuse_color = inputs['Base Color'].default_value = srgb(color)
    inputs['Roughness'].default_value = rough
    inputs['Metallic'].default_value = metal
    inputs['Coat Weight'].default_value = coat
    inputs['Coat Roughness'].default_value = .07
    if glow:
        inputs['Emission Color'].default_value = srgb(color)
        inputs['Emission Strength'].default_value = glow
    if display or grain:
        key = display or 'grain'
        if key not in bench['textures']:
            im = bpy.data.images.load(bench['output'] + '/' + key + '.png', check_existing=False)
            if grain:
                im.colorspace_settings.name = 'Non-Color'
            im.pack()
            bench['textures'][key] = im
        tex = mat.node_tree.nodes.new('ShaderNodeTexImage')
        tex.image = bench['textures'][key]
        tex.location = (-680, 50)
        if grain:
            bench['grain'][mat] = grain
            normal = mat.node_tree.nodes.new('ShaderNodeNormalMap')
            normal.location = (-320, 50)
            normal.inputs['Strength'].default_value = grain
            mat.node_tree.links.new(tex.outputs['Color'], normal.inputs['Color'])
            mat.node_tree.links.new(normal.outputs['Normal'], inputs['Normal'])
        else:
            mat.node_tree.links.new(tex.outputs['Color'], inputs['Base Color'])
            if glow:
                mat.node_tree.links.new(tex.outputs['Color'], inputs['Emission Color'])
    return mat


def palette():
    m['body'] = paint('Granite PC', '383a3e', .52, .12, .34)
    m['rubber'] = paint('Elastomer', '232529', .66, .015, .23)
    m['black'] = paint('Carbon satin', '13161a', .35, .25)
    m['gap'] = paint('Recess', '07080a', .84)
    m['alloy'] = paint('Hard anodised', '323539', .3, .68)
    m['edge'] = paint('Turned edge', '777a7b', .26, .82)
    m['steel'] = paint('Stainless', 'b9bec2', .25, .87)
    m['white'] = paint('Pad print', 'e5e8e8', .48)
    m['grey'] = paint('Laser mark', '9ba0a2', .5)
    m['red'] = paint('Cinnabar', 'eb4a2e', .38, .15)
    m['gold'] = paint('Contact', 'deb263', .22, .78)
    m['glass'] = paint('Smoked glass', '0b0f15', .15, .23, coat=.24)
    m['lens'] = paint('AR coating', '112730', .094, .44, coat=.48)
    m['iris'] = paint('Iris', '050812', .19, .34)
    m['green'] = paint('Mint indicator', '4ed395', .28, glow=.7)


def mesh(name, verts, faces, mat, smooth=True, uv=None, flat=0, flip=False):
    data = bpy.data.meshes.new(name)
    data.from_pydata([tuple((bench['origin'] + bench['basis'] @ Vector(p)) * .001) for p in verts],
                     [], [f[::-1] for f in faces] if flip else faces)
    data.materials.append(mat)
    data.update()
    if smooth:
        data.polygons.foreach_set('use_smooth', [True] * (len(faces) - flat) + [False] * flat)
    if uv is not None or mat in bench['grain']:
        layer = data.uv_layers.new().data
        if uv is not None:
            values = [c for loop in data.loops for c in uv[loop.vertex_index]]
        else:
            # Box projection in physical space keeps the mould grain at a
            # constant pitch, including across separately modelled lids.
            values = []
            for face in data.polygons:
                x, y, z = map(abs, face.normal)
                i, j = (1, 2) if x > max(y, z) else (0, 2) if y > z else (0, 1)
                for k in face.vertices:
                    co = data.vertices[k].co
                    values.extend((co[i] / .024, co[j] / .024))
        layer.foreach_set('uv', values)
    obj = bpy.data.objects.new(name, data)
    bench['collection'].objects.link(obj)
    return obj


def sections(name, rows, mat, caps=True, reverse=False):
    count = len(rows[0])
    assert all(len(row) == count for row in rows)
    faces = strips(len(rows), count)
    if caps:
        faces.extend([tuple(reversed(range(count))), tuple(range((len(rows)-1)*count, len(rows)*count))])
    return mesh(name, sum(rows, []), faces, mat, flat=2 if caps else 0, flip=reverse)


def panel(name, at, w, h, r, depth, mat, edge=.12, axis=F, roll=0, steps=12, bevel=5, back_edge=None):
    """Rolled edges independent of plan radius, unlike a bevelled cube."""
    basis, c = frame(axis, roll), Vector(at)
    e = min(edge, depth * .49, r * .95)
    back = e if back_edge is None else min(back_edge, depth * .49, r * .95)
    levels = [(back*(1-s), -depth/2 + back*(1-t)) for s,t in easing(bevel)] if back else [(0, -depth/2)]
    levels += [(e*(1-s), depth/2 - e*(1-t)) for s,t in reversed(easing(bevel))] if e else [(0, depth/2)]
    rows = [[c + basis @ Vector((x, y, z)) for x, y in outline(w - 2*d, h - 2*d, r - d, steps)]
            for d, z in levels]
    return sections(name, rows, mat)


def face(name, at, w, h, r, mat, axis=F, roll=0):
    basis = frame(axis, roll)
    points = outline(w, h, r, 18)
    return mesh(name, [Vector(at) + basis @ Vector((x, y, 0)) for x, y in points],
                     [tuple(range(len(points)))], mat, False, [(x/w+.5, y/h+.5) for x, y in points])


def lathe(name, at, profile, mat, axis=F, count=128, loop=True, mod=None):
    """Revolve (radius, distance along axis) pairs from back to face and inwards."""
    basis, c = frame(axis), Vector(at)
    verts = []
    for i, (r, z) in enumerate(profile):
        for j in range(count):
            a = tau * j / count
            radius = r + (mod[i][j] if mod else 0)
            verts.append(c + basis @ Vector((radius * cos(a), radius * sin(a), z)))
    faces = strips(len(profile), count, loop)
    if not loop:
        faces.extend([tuple(reversed(range(count))), tuple(range(len(verts)-count, len(verts)))])
    return mesh(name, verts, faces, mat, flat=0 if loop else 2)


def disc(name, at, r, depth, mat, axis=F, edge=.075, count=64):
    d, e = depth / 2, min(edge, depth * .48, r * .7)
    profile = [(r-e+e*s, -d+e-e*t) for s, t in easing(4)] if e else [(r, -d)]
    profile += [(x, -y) for x, y in reversed(profile)]
    return lathe(name, at, profile, mat, axis, count, False)


def ring(name, at, r, inside, depth, mat, axis=F, edge=.04, count=128):
    d, e = depth / 2, min(edge, depth * .46, (r - inside) * .45)
    profile = [(r-e+e*s, -d+e-e*t) for s, t in easing(3)]
    profile += [(x, -z) for x, z in reversed(profile)]
    profile += [(inside+r-x, z) for x, z in reversed(profile)]
    return lathe(name, at, profile, mat, axis, count)


def lettering(text, at, w, h, mat, axis=F, roll=0, bold=False, relief=.012):
    """Keep the artwork editable as text in the master. Fit to ink extents."""
    curve = bpy.data.curves.new(text, 'FONT')
    curve.body = text
    curve.resolution_u = 10
    curve.extrude = relief * .0005
    curve.size = .001
    if bold:
        curve.offset = .000013
    obj = bpy.data.objects.new('Mark ' + text, curve)
    obj.location = (bench['origin'] + bench['basis'] @ Vector(at)) * .001
    obj.rotation_euler = (bench['basis'] @ frame(axis, roll)).to_euler()
    obj.data.materials.append(mat)
    bench['collection'].objects.link(obj)
    obj['ink_mm'] = [float(w), float(h)]
    return obj


def fit_text():
    layer = bench['scene'].view_layers[0]
    with bpy.context.temp_override(scene=bench['scene'], view_layer=layer):
        layer.update()
        for obj in bench['scene'].objects:
            if 'ink_mm' not in obj:
                continue
            w, h = obj['ink_mm']
            bounds = [Vector(x) for x in obj.bound_box]
            lo, hi = bounds[0], bounds[6]
            if hi.x <= lo.x or hi.y <= lo.y:
                raise ValueError('No ink bounds for ' + obj.name)
            obj.scale = (w*.001 / (hi.x-lo.x), h*.001 / (hi.y-lo.y), 1)
            center = (hi + lo) * .5
            obj.location -= obj.rotation_euler.to_matrix() @ Vector((center.x*obj.scale.x, center.y*obj.scale.y, 0))
        layer.update()


def recess(shell, tool):
    """Retain the cutters and the live booleans only in the editable master."""
    mod = shell.modifiers.new(name=tool.name, type='BOOLEAN')
    mod.operation = 'DIFFERENCE'
    mod.solver = 'EXACT'
    mod.object = tool
    tool.hide_render = True
    tool.hide_viewport = True
    tool.display_type = 'WIRE'
    tool['tool'] = True


def arc_print(text, center, radius, degrees, pitch, height, ink, axis=F):
    basis = frame(axis)
    widths = {'.': .16, '1': .17, '/': .33, '"': .31, ' ': .25, '-': .45}
    advance = [widths.get(char, .61) + .16 for char in text]
    pos = -.5 * sum(advance)
    for char, step in zip(text, advance):
        angle = degrees - (pos + step/2) * pitch/.77
        pos += step
        if char == ' ':
            continue
        offset = {'.': -.39, '"': .28}.get(char, 0)
        a, r = radians(angle), radius + height * offset
        at = Vector(center) + basis @ Vector((r*cos(a), r*sin(a), 0))
        scale = {'.': .16, '-': .1, '"': .36}.get(char, 1)
        lettering(char, at, height*(step - .16), height*scale, ink, axis, angle-90, relief=.006)


def logo(at, width, mat, axis=F, roll=0):
    """Three interlocking strokes on the mould, fitted to a 2:1 print area."""
    paths = [
        [(15, 10), (38, 10), (41, 0), (57, 0), (44, 38), (38, 42), (6, 42),
         (1, 40), (0, 36), (7, 15)],
        [(60, 10), (76, 10), (65, 44), (62, 48), (57, 50), (36, 50),
         (39, 44), (47, 44), (50, 41)],
        [(79, 10), (95, 10), (86, 38), (83, 41), (78, 42), (68, 42)],
    ]
    basis = frame(axis, roll)
    for j, path in enumerate(paths):
        # Each stroke is flat ink. Split the d at its counter.
        pieces = [path] if j else [
            [(10, 12), *path[:5], (30, 31), (34, 21), (21, 21)],
            [(10, 12), (21, 21), (18, 31), (30, 31), *path[4:10]],
        ]
        for points in pieces:
            verts = [Vector(at) + basis @ Vector(((x-47.5)*width/95, (25-y)*width/95, 0))
                     for x, y in points]
            mesh('Brand ink', verts, [tuple(reversed(range(len(points))))], mat, False)


def optic(name, at, radius, sag, mat, axis=F, count=128, steps=24):
    """Spherical cap with an optically centred UV layout and finite edge slope."""
    sphere = (radius*radius + sag*sag) / (2*sag)
    basis, c = frame(axis), Vector(at)
    verts, uv = [], []
    for i in range(steps, 0, -1):
        r = radius*i/steps
        z = sqrt(sphere*sphere - r*r) - sphere + sag
        for j in range(count):
            x, y = r*cos(tau*j/count), r*sin(tau*j/count)
            verts.append(c + basis @ Vector((x, y, z)))
            uv.append((.5+x/(2*radius), .5+y/(2*radius)))
    faces = strips(steps, count)
    k = len(verts)
    verts.append(c + basis @ Vector((0, 0, sag)))
    uv.append((.5, .5))
    faces.extend((k-count+j, k-count+(j+1)%count, k) for j in range(count))
    return mesh(name, verts, faces, mat, True, uv)


def jack(at, axis, depth, outside=4.25):
    """Quarter-inch tripod bush. A narrow helical root at 20 turns per inch."""
    c, n = Vector(at), Vector(axis)
    ring('Steel collar', c-n*.13, outside, 3.17, .34, m['edge'], axis)
    ring('Tapped bore', c-n*(depth/2), 3.31, 3.09, depth, m['alloy'], axis, .026, 80)
    disc('Thread end', c-n*(depth-.05), 3.16, .1, m['gap'], axis, count=56)
    verts, faces = [], []
    basis = frame(axis)
    for j in range(int((depth-.93)*64/1.27)):
        a, z = tau*j/64, -.5-j*1.27/64
        for r, h in [(3.11,.32), (2.67,.054), (2.67,-.045), (3.11,-.32)]:
            verts.append(c + basis @ Vector((r*cos(a), r*sin(a), z+h)))
        if j:
            for i in range(3):
                k = j*4+i
                faces.append((k-4, k, k+1, k-3))
    mesh('1/4-20 helix', verts, faces, m['steel'])


def span_panel(name, start, stop, width, depth, radius, mat, edge=.32, axis=F):
    """Swept link with endpoints in the panel plane. Include rounded tips."""
    a, b = Vector(start), Vector(stop)
    delta = frame(axis).transposed() @ (b-a)
    assert abs(delta.z) < .001
    return panel(name, (a+b)/2, width, delta.length+radius*2, radius,
                 depth, mat, edge, axis, atan2(-delta.x, delta.y)*180/pi)


def usb_c(shell, at, axis, roll=0, inset=3.5):
    # Chamfered slot and a fully recessed island. Both rows stay visible at grazing angles.
    c, n, basis = Vector(at), Vector(axis), frame(axis, roll)
    recess(shell, panel('USB-C opening', c-n*(inset*.5-.25), 9.24,3.43,1.69,
                        inset+.58,m['gap'],.19,axis,roll,steps=11))
    # Return the rolled metal lip down the inside of the opening so the
    # connector tongue remains visible. No end caps at the mouth.
    profile = [(9.15,3.34,-inset),(9.15,3.34,-.31),(9.12,3.31,-.245),
               (9.01,3.20,-.205),(8.75,2.94,-.205),(8.62,2.81,-.245),
               (8.55,2.74,-.32),(8.55,2.74,-inset)]
    rim = [c + basis @ Vector((x,y,z)) for w,h,z in profile
           for x,y in outline(w,h,h*.493,14)]
    mesh('USB-C ferrule',rim,strips(len(profile),60,True),m['steel'])
    panel('Socket floor',c-n*(inset-.065),8.6,2.84,1.38,.18,m['gap'],.046,axis,roll)
    panel('Contact carrier',c-n*((inset+.98)/2),6.7,.78,.35,inset-.98,
          m['alloy'],.08,axis,roll)
    group('Data and power pads',c,basis)
    for i in range(12):
        for sign in (-1,1):
            panel('USB pad',((i-5.5)*.5,sign*.394,-1.81),
                  .22,1.35,.085,.037,m['gold'],.012,(0,sign,0),steps=3,bevel=1)
    end()


def cylinder_logo(center, radius, width, material):
    """Subdivide the ink along cylinder generators to keep it on the surface."""
    group('Curved emblem', center)
    logo((0,-radius,0),width,material)
    inv = bench['basis'].transposed()
    for obj in list(bench['collection'].objects):
        verts, faces = [], []
        for tri in obj.data.loop_triangles:
            corners = [inv @ (obj.data.vertices[i].co*1000 - bench['origin']) for i in tri.vertices]
            for j in range(22):
                poly=corners
                for direction,bound in [(1,width*(j/22-.5)),(-1,width*((j+1)/22-.5))]:
                    cut=[]
                    for a,b in zip(poly,poly[1:]+poly[:1]):
                        inside = direction*(a.x-bound) >= 0
                        if inside:
                            cut.append(a)
                        if inside != (direction*(b.x-bound) >= 0):
                            cut.append(a.lerp(b,(bound-a.x)/(b.x-a.x)))
                    poly=cut
                if len(poly)>=3:
                    faces.append(tuple(range(len(verts),len(verts)+len(poly))))
                    verts.extend([(radius*sin(v.x/radius),-radius*cos(v.x/radius),v.z) for v in poly])
        mesh('Radial pad print',verts,faces,material,False)
        obj.hide_render = True
        obj.hide_viewport = True
    end()
