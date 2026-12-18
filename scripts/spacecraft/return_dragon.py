"""The film predates the four external pods on the 2014 Dragon V2 demonstrator."""


def return_pods(capsule):
    pair = node("retro-pair", capsule, az=pi / 4)
    jets = skin()
    # Two wide ports per cluster and a smaller opening to either side.
    for sign in (-1, 1):
        for r, size, z, dx in ((1.789, 0.152, 0.706, 0.175), (1.739, 0.077, 0.887, 0.446)):
            b = sign * dx
            axis = Vector((0, -0.812, -0.583)).normalized()
            base = Vector(radial(0, r, z, b))
            for key, start, end, rad in (
                ("engine-alloy", -0.151, 0.07, 1),
                ("pilot-jet", 0.065, 0.097, 0.898),
                ("taper-felt", 0.092, 0.102, 0.784),
                ("shadow", 0.101, 0.104, 0.594),
            ):
                rod(jets, key, base + axis * start, base + axis * end, size * rad, 36)
    finish(jets, "recovery-ports", pair, jetCount=2)
    for i in range(1, 4):
        linked(pair, capsule, "retro-pair-" + str(i + 1)).rotation_euler.z = pi / 4 + i * pi / 2


def capsule_shoe(capsule):
    # Short landing pins emerge below the shield. Stow them wholly within
    # the capsule so the ascent model remains usable in a standalone viewer.
    shank = node("capsule-legs", capsule, (0, 0, 0.865), landPos=[0, 0, 0])
    toe = node("capsule-leg-1", shank, az=pi / 4)
    s = skin()
    rod(s, "titanium", radial(0, 1.381, 0.278), radial(0, 1.449, -0.067), 0.063, 22)
    rod(s, "steel", radial(0, 1.429, 0.031), radial(0, 1.543, -0.511), 0.042, 22)
    for z, r in ((0.049, 1.427), (-0.022, 1.441), (-0.446, 1.531)):
        drum(s, "engine-alloy", 0.072, z - 0.021, z + 0.021, 28, (0, -r, 0), bevel=0.004)
    drum(s, "engine-alloy", 0.147, -0.547, -0.486, 36, (0, -1.545, 0), bevel=0.014)
    drum(s, "carbon-satin", 0.192, -0.586, -0.531, 44, (0, -1.545, 0), bevel=0.011)
    finish(s, "capsule-foot", toe)
    for j in range(1, 4):
        linked(toe, shank, "capsule-leg-" + str(j + 1)).rotation_euler.z = pi / 4 + j * pi / 2


def return_dragon(root):
    trunk = cots_trunk(root, 41.006, True)
    trunk.scale.z = 0.94
    capsule = cots_capsule(root, 43.7, False)
    capsule["part"] = "return-capsule"
    capsule["landPos"] = [11.4, 0.586, 0.0]
    return_pods(capsule)
    capsule_shoe(capsule)
    s = skin()
    for a in (0, pi):
        rounded_panel(s, a, 1.836, 0.445, 0.445, 0.222, "titanium", 0.015, 0.022, "ivory")
        rounded_panel(s, a, 1.836, 0.392, 0.392, 0.195, "visor", 0.018, 0.034, "gasket")
        for t in circle(0, tau, 12)[:-1]:
            bolt(s, "steel", a + 0.135 * sin(t), 1.535, 1.836 + 0.202 * cos(t), 0.009, 0.009, n=10)
    conform(s, [(1.598, 1.316), (1.369, 2.08), (1.167, 2.762)])
    finish(s, "round-capsule-ports", capsule)
    ink = skin()
    for a in (pi / 4, 5 * pi / 4):
        spacex(ink, a, 1.518, 2.174, 0.142, False, "early-blue", "tps-tiles")
    conform(ink, [(1.598, 1.316), (1.369, 2.08), (1.167, 2.762)])
    finish(ink, "capsule-emblem", capsule)
    cots_nose(root, 46.713, False)
    for part in root.children:
        if part["part"] == "nose-cover":
            part.scale.z = 1.387 / 1.39
        if part["part"] in ("unpressurized-trunk", "nose-cover"):
            part["jettison"] = True


def reusable_2011(root):
    return_booster(root)
    return_stage(root)
    return_dragon(root)
