"""Loft the control frames made in Blender MCP and assemble the exhibit."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from surface import Studio
from coachwork import Body
from wheels import wheels
import bpy
import highland
import palladium_x
import palladium_s
import juniper

designs = {'tesla-model-3': highland, 'tesla-model-x': palladium_x, 'tesla-model-s': palladium_s, 'tesla-model-y': juniper}


def build(spec, output):
    design = designs[spec['id']]
    studio = Studio(spec)
    studio.finish('Enamel', design.paint, .255, .29, coat=.68)
    studio.finish('Solar glass', (.013,.023,.038), .115, .48, coat=.5)
    studio.finish('Satin', (.049,.053,.064), .34, .66)
    studio.finish('Graphite', (.022,.025,.032), .32, .57)
    studio.finish('Obsidian', (.006,.008,.011), .20, .28)
    studio.finish('Shutline', (.018,.019,.021), .6)
    studio.finish('Felt', (.004,.005,.006), .86)
    studio.finish('Rubber', (.014,.015,.018), .69)
    studio.finish('Brushed', (.55,.58,.61), .22, .9)
    studio.finish('Steel', (.16,.18,.20), .34, .78)
    studio.finish('Ruby', (.38,.002,.007), .21, .45)
    studio.finish('Stop', (.78,.006,.012), .25, .16, glow=.62)
    studio.finish('Ice', (.86,.94,1), .19, .2, glow=1.8)
    body = getattr(design, 'Coach', Body)(studio, design)
    body.build()
    # Include rolled arch lips in body width. Axle centres and mirror housing
    # positions are independent dimensions and must stay at their own datums.
    envelope = max(abs(v.x) for v in studio.meshes['coachwork','Enamel'][0])
    scale = spec['width'] / (2*envelope)
    wheels(body)
    design.details(body)
    for (group, _), (verts, _, _) in studio.meshes.items():
        if group in ('coachwork', 'fascia', 'headlights', 'badges'):
            for v in verts:
                v.x *= scale
    scene = studio.assemble()
    name = spec['id'] + ('-master' if spec.get('surfaceSamples',1)>1 else '')
    filename = Path(output) / (name+'.blend')
    bpy.context.window.scene = scene
    bpy.ops.wm.save_as_mainfile(filepath=str(filename), compress=True)
    print(filename, len(scene.objects), 'objects',sum(len(o.data.polygons) for o in scene.objects),'faces')
    return scene


if __name__ == '__main__':
    import json
    bpy.ops.wm.read_factory_settings(use_empty=True)
    spec = json.loads(sys.argv[-1])
    folder = Path('output/tesla').resolve()
    filename = str(folder/(spec['id']+'-guides.blend'))
    with bpy.data.libraries.load(filename) as (_, target):
        target.scenes = [spec['id']+getattr(designs[spec['id']], 'guide_suffix', '-guides')]
    guides = target.scenes[0]
    if guides is None:
        raise ValueError('Missing current guide scene. Regenerate with prepare.mjs and Blender MCP.')
    design = designs[spec['id']]
    # The saved MCP frames are editable. Their evaluated control points drive the loft.
    def frame(obj):
        points = [(obj.matrix_world @ p.co.xyz)*1000 for p in obj.data.splines[0].points]
        c, rail, sill, shoulder = points
        return tuple(round(x, 2) for x in (c.y+spec['length']/2, c.z, rail.z, rail.x, sill.z, shoulder.z, shoulder.x))
    design.sections = sorted(frame(o) for o in guides.objects if o.name.startswith('Frame '))
    if design == highland:
        # Read the die and centreline profile from the same editable guide scene.
        def controls(name):
            obj = next(o for o in guides.objects if o.name.split('.')[0] == name)
            return [(obj.matrix_world @ p.co.xyz)*1000 for p in obj.data.splines[0].points]
        design.quarter = [(round(p.y+spec['length']/2,2),round(p.x,2),round(p.z,2))
                          for p in controls('Quarter crown')]
        design.door_cuts = {
            name: [(round(p.z,2),round(p.y+spec['length']/2,2)) for p in controls(name)]
            for name in design.door_cuts
        }
        design.door_relief = [(round(p.z-390,2),round(p.x-890,2)) for p in controls('Door die')]
        design.tail = [(round(p.z,2),round(spec['length']/2-p.y,2),sweep)
                       for p,(_,_,sweep) in zip(controls('Rear valance'),design.tail,strict=True)]
    if '--master' in sys.argv:
        if design != highland:
            raise ValueError('High-density export only supports Highland')
        spec['surfaceSamples'] = 4
    build(spec, folder)
    if '--master' not in sys.argv:
        bpy.ops.export_scene.gltf(filepath=str(folder/(spec['id']+'.glb')), export_format='GLB',
                              use_active_scene=True, export_apply=True, export_yup=True)
