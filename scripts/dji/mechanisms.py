"""Local motion axes in the millimetre bench. Bind only the open group."""


def joint(label, at=zero):
    # Mesh positions in the workshop are pre-transformed. Compensate with
    # the inverse parent, leaving editable text, cutters and nested joints intact.
    col = bench['collection']
    center = (bench['origin'] + bench['basis'] @ Vector(at)) * .001
    parent = bpy.data.objects.new('axis-' + label, None)
    parent.location = center
    parent.empty_display_type = 'PLAIN_AXES'
    parent.empty_display_size = .004
    for obj in col.all_objects:
        if obj.parent is None:
            obj.parent = parent
            obj.matrix_parent_inverse = Matrix.Translation(-center)
    col.objects.link(parent)
    return parent


def fan_joint(side, front):
    suffix = ('front-' if front else 'rear-') + ('left' if side < 0 else 'right')
    return joint('rotor-' + suffix)


def clear_finish(name, tint, opacity, rough=.13, coat=.41):
    mat = paint(name, tint, rough, .09, coat=coat)
    shader = next(n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    shader.inputs['Alpha'].default_value = opacity
    mat.surface_render_method = 'BLENDED'
    mat.use_backface_culling = True
    return mat


def closed_curve(points, steps=6):
    # Uniform cubic interpolation of a small number of measured landmarks.
    pts = [Vector(x) for x in points]
    result = []
    for i in range(len(pts)):
        a, b, c, d = (pts[j % len(pts)] for j in range(i-1, i+3))
        for k in range(steps):
            t = k / steps
            result.append(b + .5*t*((c-a) + t*((2*a-5*b+4*c-d) + t*(3*(b-c)-a+d))))
    return result
