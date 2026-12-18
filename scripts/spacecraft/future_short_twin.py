"""Three narrow core study, distinguished by the individual short side noses."""


def short_sides(root, first, parts):
    pitch = 4.013
    right = node("side-booster-right", root, (pitch, 0, 0))
    for child in first.children:
        if child["part"] == "pearl-barrel" or child["part"] in parts:
            linked(child, right, child["part"])
    ogive_side(right, 1.8, 30.894, 31.817, 36.534)
    for z, lower in ((6.943, True), (29.896, False)):
        for side in (-1, 1):
            study_saddle(first, side * pi / 2, 1.8, pitch / 2, z, lower)
        study_saddle(right, -pi / 2, 1.8, pitch / 2, z, lower)
    left = linked(right, root, "side-booster-left")
    left.location = (-pitch, 0, 0)
    left.rotation_euler.z = pi


def study_m2_triple(root):
    first = single_bell_lower(root)
    short_sides(root, first, ("merlin-2", "aft-recess", "short-metal-cuff"))
    short_nine_shell(root)
