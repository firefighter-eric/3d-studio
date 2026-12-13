"""Run in Blender MCP with the vehicle spec, design sections and output path.
Only creates a dedicated guide scene. The active scene/file stays untouched.
"""
import bpy
from math import sin, cos, pi

guide_name = spec['id']+guide_suffix
old = bpy.data.scenes.get(guide_name)
if old and old.get('teslaWorkshop') and old != bpy.context.scene:
    for obj in list(old.objects):
        bpy.data.objects.remove(obj, do_unlink=True)
    bpy.data.scenes.remove(old)
scene = bpy.data.scenes.new(guide_name)
scene['teslaWorkshop'] = True


def control(name, points, cyclic=False):
    shape = bpy.data.curves.new(name, 'CURVE')
    shape.dimensions = '3D'
    line = shape.splines.new('POLY')
    line.points.add(len(points)-1)
    for p, (x, y, z) in zip(line.points, points):
        p.co = x/1000, (y-spec['length']/2)/1000, z/1000, 1
    line.use_cyclic_u = cyclic
    obj = bpy.data.objects.new(name, shape)
    scene.collection.objects.link(obj)


for s, top, edge, rail, belt, shoulder, width in sections:
    control('Frame %04d' % s, [(0,s,top),(rail,s,edge),(width-83,s,belt),(width,s,shoulder)])
for sign in [-1, 1]:
    for j, y in enumerate([spec['front'], spec['front']+spec['wheelbase']]):
        w, ratio, size = spec['tires'][j]
        r = w*ratio/100+size*12.7
        x = sign*spec['track'][j]/2
        control('Tyre envelope', [(x,y+r*cos(i*pi/48),r+r*sin(i*pi/48)) for i in range(96)],True)
        control('Arch return', [(sign*spec['width']/2,y+(r+49)*cos(i*pi/48),r+(r+49)*sin(i*pi/48))
                                for i in range(49)])
    control('Shoulder rail', [(sign*width,s,shoulder) for s,top,edge,rail,belt,shoulder,width in sections])
    control('Canopy edge', [(sign*rail,s,edge) for s,top,edge,rail,belt,shoulder,width in sections])
for name, data in [('Front fascia',nose), ('Rear valance',tail)]:
    control(name, [(0,d if name=='Front fascia' else spec['length']-d,z) for z,d,sweep in data])
    control(name+' return', [(spec['width']/2,d+sweep if name=='Front fascia' else spec['length']-d-sweep,z)
                             for z,d,sweep in data])
if spec['id'] == 'tesla-model-3':
    control('Quarter crown', [(x,y,z) for y,x,z in quarter])
    for name, data in door_cuts.items():
        control(name, [(890,y,z) for z,y in data])
    control('Door die', [(890+x,2400,390+z) for z,x in door_relief])
print(scene.name, len(scene.objects), 'control curves')
bpy.ops.wm.save_as_mainfile(filepath=destination, copy=True, compress=True)
