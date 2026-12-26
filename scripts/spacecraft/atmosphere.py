# Cycles ignores the GLB's single-sided flag on transparent meshes. Only
# the far side of the inward-facing atmosphere should outline the planet.
def atmosphere_rim(mat):
    tree = mat.node_tree
    shader = next(n for n in tree.nodes if n.type == "BSDF_PRINCIPLED")
    alpha = shader.inputs["Alpha"]
    mask = tree.nodes.new("ShaderNodeMath")
    mask.operation = "MULTIPLY_ADD"
    mask.inputs[1].default_value = -alpha.default_value
    mask.inputs[2].default_value = alpha.default_value
    geometry = tree.nodes.new("ShaderNodeNewGeometry")
    geometry.location = (-934, -452)
    mask.location = (-576, -456)
    tree.links.new(geometry.outputs["Backfacing"], mask.inputs[0])
    tree.links.new(mask.outputs[0], alpha)
