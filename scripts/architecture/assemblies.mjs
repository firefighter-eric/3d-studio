// An opt-in block of plain Python functions lets large models share
// details without sending every helper in every Blender MCP request.
// Keep the original order and include transitive references. Scanning
// identifiers conservatively can also keep helpers mentioned in comments.
function assemblyPrelude(common) {
  const [prelude, ...blocks] = common.split(/^# Assembly helpers *$/m)
  if (!blocks.length) return () => common
  if (blocks.length !== 1) throw Error('Expected one assembly helper block')
  const definitions = new Map()
  let name
  for (const line of blocks[0].split('\n')) {
    if (line && !/^[\s#]/.test(line)) {
      const match = /^def ([A-Za-z_]\w*)\(/.exec(line)
      if (!match || definitions.has(match[1])) throw Error('Expected a unique helper function on line ' + line)
      name = match[1]
      definitions.set(name, '')
    }
    if (name) definitions.set(name, definitions.get(name) + line + '\n')
  }
  return code => {
    const used = new Set()
    function include(text) {
      for (const word of text.match(/[A-Za-z_]\w*/g) ?? []) {
        if (definitions.has(word) && !used.has(word)) {
          used.add(word)
          include(definitions.get(word))
        }
      }
    }
    include(code)
    return prelude + [...definitions].filter(([id]) => used.has(id)).map(([,fn]) => fn).join('')
  }
}

// Large buildings are edited as independent assemblies in a separate editable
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
  // Inline the token and index. Global STEP and TOKEN assignments would
  // overwrite constants in the model after its functions were defined.
  const key = JSON.stringify(token)
  const start = `if any(scene.get("assembly_token") == ${key} for scene in bpy.data.scenes):
    raise RuntimeError("Assembly already started")
${init}
scene["assembly_token"]=${key}`
  const resume = step => `scene=next((s for s in bpy.data.scenes if s.get("assembly_token")==${key}),None)
if scene is None or scene.get("assembly_next")!=${step}:
    raise RuntimeError("Missing scene or wrong assembly order")
if any(w.scene==scene for w in bpy.context.window_manager.windows):
    raise RuntimeError("Study is open for editing")
workshop["scene"]=scene
root=next(o for o in scene.objects if o.get("part")==MODEL and o.get("authoring")=="Blender MCP")
materials.update(scene["assembly_materials"].items())`
  const save = step => `scene["assembly_materials"]=dict(materials)
scene["assembly_next"]=${step + 1}
scene.view_layers[0].update()
print("ASSEMBLY COMPLETE",MODEL,${step},len(scene.objects))`
  const deliver = `del scene["assembly_materials"]
del scene["assembly_next"]
del scene["assembly_token"]
${end}`
  const calls = names.map(name => name + '(root)')
  const prelude = assemblyPrelude(common)
  const scripts = names.map((name,i) => {
    const code = parts[i*2+1]
    if (!code.includes('def ' + calls[i] + ':')) throw Error('Missing assembly ' + name)
    const body = [code, i === 0 ? start : resume(i+1), calls[i],
      i === names.length-1 ? deliver : save(i+1)].join('\n')
    return prelude(body) + '\n' + body
  })
  const archive = source + '\ndef build(root):\n    ' + calls.join('\n    ') + '\n' + lifecycle
  return { scripts, archive }
}
