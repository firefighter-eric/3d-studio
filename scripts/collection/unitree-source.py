"""Prepare a static visual-only glTF from a pinned Unitree ROS checkout.

No dynamics, collision geometry, controllers or executable package files are
loaded. Input lengths and angles retain URDF's metre/radian conventions.
"""
from hashlib import sha256
import json
from math import cos, radians, sin
from pathlib import Path
import os
import struct
import sys
from xml.etree import ElementTree as XML

ROOT = Path(os.environ.get('UNITREE_ROS_PATH', 'output/collection/sources/unitree'))
LOCK = json.loads(Path(__file__).with_name('unitree-lock.json').read_text())


def checked(path, digest):
    data = (ROOT / path).read_bytes()
    if sha256(data).hexdigest() != digest:
        raise ValueError('Unexpected Unitree input: ' + path)
    return data


def pose(key):
    # Indicative display pose with level soles and arms clear of the pelvis.
    values = {}
    if key == 'unitree-go2':
        for leg in ('FL','FR','RL','RR'):
            # Pose fitted to three full-body views on the Unitree store.
            values[leg + '_thigh_joint'] = radians(30)
            values[leg + '_calf_joint'] = radians(-80)
        return values
    if key != 'unitree-g1':
        raise ValueError('Unknown display pose')
    for side, sign in [('left', 1), ('right', -1)]:
        for joint, value in [('hip_pitch', -.095), ('knee', .190), ('ankle_pitch', -.095),
                             ('shoulder_pitch', .159), ('shoulder_roll', sign * .13475),
                             ('shoulder_yaw', -sign * .055), ('elbow', 1.07),
                             ('wrist_roll', sign * .05)]:
            values[side + '_' + joint + '_joint'] = value
    return values


def triple(text):
    a, b, c = map(float, text.split())
    return a, b, c


def mm(a, b):
    return tuple(tuple(sum(v*w for v,w in zip(row,col)) for col in zip(*b)) for row in a)


def rotate(axis, angle):
    x,y,z = axis
    c,s,t = cos(angle), sin(angle), 1-cos(angle)
    return ((t*x*x+c, t*x*y-s*z, t*x*z+s*y, 0),
            (t*x*y+s*z, t*y*y+c, t*y*z-s*x, 0),
            (t*x*z-s*y, t*y*z+s*x, t*z*z+c, 0),
            (0,0,0,1))


def origin(node):
    attrs = node.find('origin')
    fields = attrs.attrib if attrs is not None else {}
    x,y,z = triple(fields.get('xyz', '0 0 0'))
    roll,pitch,yaw = triple(fields.get('rpy', '0 0 0'))
    result = ((1,0,0,x), (0,1,0,y), (0,0,1,z), (0,0,0,1))
    for axis,angle in [((0,0,1),yaw), ((0,1,0),pitch), ((1,0,0),roll)]:
        result = mm(result, rotate(axis, angle))
    return result


def links(root, angles):
    joints = {j.find('child').get('link'): j for j in root.findall('joint')}
    expected = set(angles)
    frames = {}
    def locate(name):
        if name in frames:
            return frames[name]
        if name not in joints:
            # URDF forward X, left Y, up Z to GLB front +Z, right +X, up Y.
            return ((0,1,0,0), (0,0,1,0), (1,0,0,0), (0,0,0,1))
        joint = joints[name]
        transform = mm(locate(joint.find('parent').get('link')), origin(joint))
        key = joint.get('name')
        if key in angles:
            expected.discard(key)
            limits = joint.find('limit')
            value = angles[key]
            if not float(limits.get('lower')) <= value <= float(limits.get('upper')):
                raise ValueError('Out of range pose for ' + key)
            transform = mm(transform, rotate(triple(joint.find('axis').get('xyz')), value))
        frames[name] = transform
        return transform
    for link in root.findall('link'):
        name = link.get('name')
        for visual in link.findall('visual'):
            path = visual.find('geometry/mesh').get('filename')
            yield name, path, mm(locate(name), origin(visual))
    if expected:
        raise ValueError('Pose contains unknown joints: ' + repr(expected))


def stl(data):
    count, = struct.unpack_from('<I', data, 80)
    if len(data) != 84 + count * 50:
        raise ValueError('Expected binary STL')
    # Preserve all distinct CAD samples. Only weld identical coordinates.
    vertices, indices = {}, []
    for row in struct.iter_unpack('<12x9f2x', memoryview(data)[84:]):
        for i in (0,3,6):
            indices.append(vertices.setdefault(row[i:i+3], len(vertices)))
    return [('visual', list(vertices), indices)]


def collada(data):
    # Only the single, static mesh nodes in this pinned Go2 revision. Read
    # positions, faces and material boundaries, ignoring cameras and shaders.
    root = XML.fromstring(data)
    for node in root.iter():
        node.tag = node.tag.split('}')[-1]
    if root.findtext('asset/up_axis') != 'Z_UP' or float(root.find('asset/unit').get('meter')) != 1:
        raise ValueError('Unexpected Go2 units or up axis')
    geometry, = root.findall('library_geometries/geometry')
    node, = root.findall('library_visual_scenes/visual_scene/node')
    instance = node.find('instance_geometry')
    if instance.get('url') != '#' + geometry.get('id'):
        raise ValueError('Unexpected geometry instance')
    # Preserve the DAE's own basis and local offsets, including the soles.
    flat = tuple(map(float, node.findtext('matrix').split()))
    if len(flat) != 16 or flat[12:] != (0,0,0,1):
        raise ValueError('Unexpected DAE node transform')
    matrix = tuple(zip(*[iter(flat)]*4))
    mesh = geometry.find('mesh')
    positions = mesh.find("vertices/input[@semantic='POSITION']").get('source')[1:]
    source = next(s for s in mesh.findall('source') if s.get('id') == positions)
    accessor = source.find('technique_common/accessor')
    if accessor.get('stride') != '3':
        raise ValueError('Expected 3D positions')
    array = map(float, source.findtext('float_array').split())
    vertices = [transform(matrix, v) for v in zip(*[array]*3)]
    if len(vertices) != int(accessor.get('count')):
        raise ValueError('Inconsistent DAE position count')
    labels = {'深色橡胶':'shell', '白色logo':'mark', '黑色贴纸':'decal',
              '黑色金属':'metal', '黑色塑料':'polymer', '黑色足端':'sole', 'Material':'silver'}
    groups = []
    for triangles in mesh.findall('triangles'):
        name = triangles.get('material').split('-')[0].split('_')[0]
        stride = 1 + max(int(i.get('offset')) for i in triangles.findall('input'))
        i = int(triangles.find("input[@semantic='VERTEX']").get('offset'))
        ids = list(map(int, triangles.findtext('p').split()))[i::stride]
        if len(ids) != 3 * int(triangles.get('count')) or min(ids) < 0 or max(ids) >= len(vertices):
            raise ValueError('Inconsistent DAE faces')
        local = {}
        indices = [local.setdefault(j, len(local)) for j in ids]
        groups.append((labels[name], [vertices[j] for j in local], indices))
    return groups


def transform(mat, vertex):
    x,y,z = vertex
    return tuple(a*x+b*y+c*z+d for a,b,c,d in mat[:3])


def write_glb(parts, stamp, target):
    # Tiny staging file so Blender MCP can import one self-contained asset
    # without parsing arbitrary local input files in the interactive session.
    binary = bytearray()
    doc = dict(scene=0, scenes=[dict(nodes=[])], asset=dict(version='2.0', copyright=stamp),
               buffers=[], bufferViews=[], accessors=[], nodes=[], meshes=[])
    def stream(values, vertices):
        index = len(doc['accessors'])
        start = len(binary)
        if vertices:
            fmt, kind, component, job = '<fff', 'VEC3', 5126, 34962
            bounds = dict(min=list(map(min,zip(*values))), max=list(map(max,zip(*values))))
        else:
            fmt, kind, component, job = '<I', 'SCALAR', 5125, 34963
            bounds = {}
        pack = struct.Struct(fmt).pack
        if vertices:
            binary.extend(b''.join(pack(*p) for p in values))
        else:
            binary.extend(b''.join(pack(i) for i in values))
        doc['bufferViews'].append(dict(buffer=0, byteOffset=start, byteLength=len(binary)-start, target=job))
        doc['accessors'].append(dict(bufferView=index, componentType=component, count=len(values), type=kind, **bounds))
        return index

    floor = min(p[1] for _,vs,_ in parts for p in vs)
    for name,vertices,indices in parts:
        coords = [(x,y-floor,z) for x,y,z in vertices]
        primitive = dict(attributes=dict(POSITION=stream(coords, True)), indices=stream(indices, False))
        index = len(doc['nodes'])
        doc['meshes'].append(dict(name=name, primitives=[primitive]))
        doc['nodes'].append(dict(name=name, mesh=index))
        doc['scenes'][0]['nodes'].append(index)

    doc['buffers'].append(dict(byteLength=len(binary)))
    content = json.dumps(doc, separators=(',', ':')).encode()
    content += b' ' * (-len(content) % 4)
    header = struct.pack('<4sIII4s', b'glTF', 2, 28+len(content)+len(binary), len(content), b'JSON')
    target.write_bytes(header + content + struct.pack('<I4s', len(binary), b'BIN\0') + binary)
    return floor


def stage(key):
    spec = LOCK['models'][key]
    notice = checked('LICENSE', LOCK['notice'])
    if Path('public/models/collection/unitree-LICENSE.txt').read_bytes() != notice:
        raise ValueError('Published license differs from source')
    robot = XML.fromstring(checked(spec['urdf'], spec['sha256']))
    parts, assets, frames = [], {}, {}
    angles = pose(key)
    for link, mesh, matrix in links(robot, angles):
        path = ('robots/' + mesh[len('package://'):] if mesh.startswith('package://')
                else (Path(spec['urdf']).parent / mesh).as_posix())
        if path not in assets:
            data = checked(path, spec['meshes'][path])
            assets[path] = collada(data) if path.endswith('.dae') else stl(data)
        frames[link] = matrix
        for label,positions,indices in assets[path]:
            parts.append((link+'__'+label, [transform(matrix,v) for v in positions], indices))
    if assets.keys() != spec['meshes'].keys():
        raise ValueError('Unexpected visual input set')
    target = Path('output/collection') / key
    target.mkdir(exist_ok=True, parents=True)
    floor = write_glb(parts, notice.decode(), target / 'visuals.glb')
    # Carry local mounting planes to Blender for accurate trim placement.
    basis = {name: [[x[3]*1000, -z[3]*1000, (y[3]-floor)*1000],
                    [x[:3], [-v for v in z[:3]], y[:3]]]
             for name,(x,y,z,_) in frames.items()}
    (target / 'frames.json').write_text(json.dumps(basis))
    print('Unitree', key, len(parts), 'components,', sum(len(ix)//3 for _,_,ix in parts), 'source triangles')


if __name__ == '__main__':
    stage(sys.argv[1])
