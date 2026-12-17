"""Blender MCP workshop. Metres, Z up, zero azimuth faces -Y (+Z after glTF export)."""

from math import sin, cos, pi, tau, sqrt
from mathutils import Vector
import bpy

# Base colours are display sRGB. Store linear reflectance on the shader.
finishes = {
    "brushed-aluminium": ("d1d3d6", 0.64, 0.344),
    "ceramic-white": ("f2f2f0", 0.14, 0.34),
    "enamel": ("fafaf9", 0.07, 0.26),
    "ivory": ("d7d9d8", 0.24, 0.42),
    "seam": ("92989e", 0.53, 0.47),
    "seal": ("303439", 0.16, 0.54),
    "carbon": ("17191c", 0.25, 0.36),
    "carbon-satin": ("28292c", 0.44, 0.32),
    "ceramic-black": ("111316", 0.12, 0.66),
    "shadow": ("060709", 0.0, 0.85),
    "titanium": ("737984", 0.82, 0.36),
    "steel": ("b9c0c5", 0.86, 0.28),
    "rim": ("e6e8e8", 0.85, 0.21),
    "bell-alloy": ("a3a09b", 0.79, 0.38),
    "engine-alloy": ("555960", 0.78, 0.4),
    "heat": ("544035", 0.69, 0.53),
    "copper": ("aa663b", 0.8, 0.38),
    "brass": ("caae70", 0.74, 0.32),
    "navy": ("0a3861", 0.13, 0.35),
    "red": ("ba2534", 0.12, 0.4),
    "oxide": ("954735", 0.36, 0.46),
}
materials = {}
workshop = {}
origin = (0, 0, 0)


def material(key):
    if key not in materials:
        color, metal, rough = finishes[key]
        srgb = [int(color[i : i + 2], 16) / 255 for i in (0, 2, 4)]
        rgba = tuple((v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4) for v in srgb) + (1.0,)
        mat = bpy.data.materials.new("Space." + key)
        mat.use_nodes = True
        shader = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        shader.inputs["Base Color"].default_value = rgba
        shader.inputs["Metallic"].default_value = metal
        shader.inputs["Roughness"].default_value = rough
        mat.diffuse_color = rgba
        materials[key] = mat
    return materials[key]


def radial(a, r, z, tangent=0):
    return (r * sin(a) + tangent * cos(a), -r * cos(a) + tangent * sin(a), z)


def node(name, parent, at=origin, az=0, data=None, **properties):
    obj = bpy.data.objects.new("Flight." + name, data)
    workshop["scene"].collection.objects.link(obj)
    obj.parent, obj.location = parent, at
    obj.rotation_euler.z = az
    obj["part"] = name
    for key, value in properties.items():
        obj[key] = value
    return obj


def linked(src, parent, label):
    """Use real Blender linked mesh data so an edit reaches every matching engine."""
    dst = node(label, parent, data=src.data)
    dst.matrix_basis = src.matrix_basis.copy()
    for key, value in src.items():
        if key != "part":
            dst[key] = value
    for child in src.children:
        linked(child, dst, child["part"])
    return dst


def circle(a, b, count):
    return [a + (b - a) * i / count for i in range(count + 1)]


def skin():
    """One editable static assembly. Keep movable pieces on separate origins."""
    return {"v": [], "f": [], "slots": [], "smooth": [], "keys": {}}


def face(s, key, indices, smooth=False):
    s["f"].append(indices)
    s["slots"].append(s["keys"].setdefault(key, len(s["keys"])))
    s["smooth"].append(smooth)


def finish(s, name, parent, at=origin, az=0, **props):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(s["v"], [], s["f"])
    for key in s["keys"]:
        mesh.materials.append(material(key))
    mesh.polygons.foreach_set("material_index", s["slots"])
    mesh.polygons.foreach_set("use_smooth", s["smooth"])
    mesh.update()
    return node(name, parent, at, az, mesh, **props)


def loft(s, key, rows, closed=True, smooth=True, caps=False):
    last = None
    for row in rows:
        cur = list(range(len(s["v"]), len(s["v"]) + len(row)))
        s["v"].extend(row)
        if last is None:
            if caps:
                face(s, key, cur[::-1])
        else:
            n = max(len(cur), len(last))
            for i in range(n if closed else n - 1):
                j = (i + 1) % n
                if len(cur) == 1:
                    face(s, key, [last[i], last[j], cur[0]], smooth)
                elif len(last) == 1:
                    face(s, key, [last[0], cur[j], cur[i]], smooth)
                else:
                    face(s, key, [last[i], last[j], cur[j], cur[i]], smooth)
        last = cur
    if caps:
        face(s, key, last)


def turn(s, key, profile, n=96, at=origin, arc=None, smooth=True):
    phis = circle(*arc, n) if arc else [i * tau / n for i in range(n)]
    cs = [(sin(a), -cos(a)) for a in phis]
    x, y, z = at
    rows = [
        [(x + r * u, y + r * v, z + t) for u, v in cs] if r > 1e-7 else [(x, y, z + t)] for r, t in profile
    ]
    loft(s, key, rows, arc is None, smooth)


def drum(s, key, r, lo, hi, n=96, at=origin, bevel=0):
    b = min(bevel, (hi - lo) * 0.48, r * 0.45)
    profile = (
        [(r, lo), (r, hi)]
        if b == 0
        else [
            (r - b, lo),
            (r - 0.28 * b, lo + 0.28 * b),
            (r, lo + b),
            (r, hi - b),
            (r - 0.28 * b, hi - 0.28 * b),
            (r - b, hi),
        ]
    )
    turn(s, key, profile, n, at)
    # Split normals at the flat end caps.
    for z, d in ((lo, -1), (hi, 1)):
        start = len(s["v"])
        s["v"].extend(
            (at[0] + (r - b) * sin(tau * i / n), at[1] - (r - b) * cos(tau * i / n), at[2] + z)
            for i in range(n)
        )
        face(s, key, list(range(start, start + n))[::d])


def ring(s, key, r, z, wire, n=96, m=8, at=origin, arc=None):
    turn(s, key, [(r + wire * cos(t), z + wire * sin(t)) for t in circle(0, tau, m)], n, at, arc)


def band(s, key, r, z, h, n=128, arc=None):
    turn(s, key, [(r, z - h / 2), (r, z + h / 2)], n, arc=arc)


def box(s, key, center, size, az=0, bevel=0, tilt=0):
    x, y, z = center
    w, d, h = (s / 2 for s in size)
    b = min(bevel, 0.94 * w, 0.94 * d, 0.94 * h)
    co, si, ct, st = cos(az), sin(az), cos(tilt), sin(tilt)

    def pt(u, v, t):
        a = v * ct - t * st
        return (x + u * co - a * si, y + u * si + a * co, z + v * st + t * ct)

    rows = []
    for t, edge in [(-h, 0.72 * b), (-h + b, 0), (h - b, 0), (h, 0.72 * b)] if b else [(-h, 0), (h, 0)]:
        row = []
        for i, (u, v) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
            if b:
                for a in circle(i * pi / 2, (i + 1) * pi / 2, 2):
                    row.append(pt(u * (w - b) + (b - edge) * cos(a), v * (d - b) + (b - edge) * sin(a), t))
            else:
                row.append(pt(u * w, v * d, t))
        rows.append(row)
    loft(s, key, rows, smooth=False, caps=True)


def tube(s, key, path, r, n=12, caps=True):
    pts = [Vector(p) for p in path]
    rows, tangent = [], None
    for i, p in enumerate(pts):
        normal = (pts[min(i + 1, len(pts) - 1)] - pts[max(0, i - 1)]).normalized()
        if tangent is None:
            tangent = normal.orthogonal().normalized()
        bitangent = normal.cross(tangent).normalized()
        tangent = bitangent.cross(normal)
        rad = r[i] if isinstance(r, (list, tuple)) else r
        rows.append(
            [tuple(p + rad * (tangent * cos(j * tau / n) + bitangent * sin(j * tau / n))) for j in range(n)]
        )
    loft(s, key, rows, smooth=n > 6, caps=caps)


def rod(s, key, a, b, r, n=10):
    tube(s, key, [a, b], r, n)


def pipe(s, key, path, r, n=10):
    pts = [Vector(p) for p in path]
    curve = [pts[0]]
    for i, b in enumerate(pts[1:-1], 1):
        a, c = b.lerp(pts[i - 1], 0.26), b.lerp(pts[i + 1], 0.26)
        curve.extend((1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c for t in circle(0, 1, 5))
    tube(s, key, curve + [pts[-1]], r, n)


def plate(s, key, a, r, z, width, height, depth, b=0, dx=0):
    box(s, key, radial(a, r, z, dx), (width, depth, height), a, b)


def bolt(s, key, a, r, z, size, length, dx=0, n=6):
    rod(s, key, radial(a, r, z, dx), radial(a, r + length, z, dx), size, n)
