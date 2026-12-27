// Large buildings are edited as independent assemblies in a single temporary
// scene. Only the last assembly exports it. The background archive builds all
// parts in order, with exactly the same source and material keys.
export function assemblies(source, lifecycle, token) {
  const [common, ...parts] = source.split(/^# Assembly: ([a-z][a-z0-9_]*) *$/m)
  if (!parts.length) return null
  const names = parts.filter((_,i) => i % 2 === 0)
  if (names.length < 2 || new Set(names).size !== names.length) throw Error('Expected unique assemblies')
  const cycle = lifecycle.split(/^build\(root\)$/m)
  if (cycle.length !== 2) throw Error('Expected one build call')
  const [init, end] = cycle
  const start = `if any(scene.get("assembly_token") == TOKEN for scene in bpy.data.scenes):
    raise RuntimeError("Assembly already started")
${init}
scene["assembly_token"]=TOKEN`
  const resume = `scene=next((s for s in bpy.data.scenes if s.get("assembly_token")==TOKEN),None)
if scene is None or scene.get("assembly_next")!=STEP:
    raise RuntimeError("Missing scene or wrong assembly order")
if any(w.scene==scene for w in bpy.context.window_manager.windows):
    raise RuntimeError("Study is open for editing")
workshop["scene"]=scene
root=next(o for o in scene.objects if o.get("part")==MODEL and o.get("authoring")=="Blender MCP")
materials.update(scene["assembly_materials"].items())`
  const save = `scene["assembly_materials"]=dict(materials)
scene["assembly_next"]=STEP+1
scene.view_layers[0].update()
print("ASSEMBLY COMPLETE",MODEL,STEP,len(scene.objects))`
  const deliver = `del scene["assembly_materials"]
del scene["assembly_next"]
del scene["assembly_token"]
${end}`
  const calls = names.map(name => name + '(root)')
  const scripts = names.map((name,i) => {
    const code = parts[i*2+1]
    if (!code.includes('def ' + calls[i] + ':')) throw Error('Missing assembly ' + name)
    return [common,code,'TOKEN=' + JSON.stringify(token),'STEP=' + (i+1),
      i === 0 ? start : resume,calls[i],i === names.length-1 ? deliver : save].join('\n')
  })
  const archive = source + '\ndef build(root):\n    ' + calls.join('\n    ') + '\n' + lifecycle
  return { scripts, archive }
}
