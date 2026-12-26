"""Oblique Raptor plinth, two anchor positions and the lobby glazing.
The return segment informs the diagonal braces and ceiling camera but does
not establish an exact floor plan. The stage is an editable interpretation.
"""

EG_ANGLE = -0.7424
EG_ORIGIN = (-0.4042, 3.0945, 0)


def eg_window(lobby):
    s = skin()
    # Daylit structural glazing, exposed diagonal braces, and a suspended
    # black camera. The section is open on three sides for a clear view.
    for j in range(7):
        x = -3.427 + 1.528 * j
        box(s, "mc-glass", (x, 2.226, 2.112), (1.516, 0.017, 3.972))
        for z in (0.164, 3.168, 4.026):
            box(s, "mc-monitor", (x, 2.202, z), (1.537, 0.103, 0.062), bevel=0.005)
        for d in (-1, 1):
            box(s, "air-key", (x + d * 0.763, 2.22, 2.115), (0.028, 0.148, 3.977))
            for z in (0.268, 3.082, 3.978):
                box(s, "mc-profile", (x + d * 0.712, 2.177, z), (0.073, 0.048, 0.094), bevel=0.008)
                rod(s, "air-trim", (x + d * 0.71, 2.165, z), (x + d * 0.71, 2.144, z), 0.012, 6)
    for k in (0, 1):
        for d in (-1, 1):
            x = -1.76 + 5.045 * k
            sb_line(s, "mc-wall", (x + d * 0.16, 2.011, 0.12), (x + d * 2.39, 2.011, 4.104), 0.172, 0.2)
            box(s, "sb-zinc", (x + d * 0.154, 2.008, 0.211), (0.329, 0.336, 0.184), bevel=0.019)
    box(s, "mc-wall", (1.154, 2.044, 4.211), (10.686, 0.629, 0.319), bevel=0.012)
    box(s, "mc-wall", (4.115, 1.704, 3.932), (4.698, 0.062, 0.176))
    box(s, "mc-wall", (4.116, 1.972, 3.826), (4.717, 0.572, 0.041))
    for j in range(9):
        drum(s, "mc-light", 0.038, 3.799, 3.816, 20, (2.064 + 0.51 * j, 1.951, 0))
    finish(s, "eg-braced-wall", lobby)
    s = skin()
    drum(s, "air-key", 0.093, -0.068, 0, 40, bevel=0.01)
    box(s, "air-night", (0, 0, -0.134), (0.112, 0.157, 0.157), bevel=0.026)
    rod(s, "air-key", (-0.084, 0, -0.139), (0.084, 0, -0.139), 0.061, 30)
    for i in range(3):
        rod(
            s,
            ["air-key", "air-night", "air-lens"][i],
            (0, -0.063 - 0.024 * i, -0.119),
            (0, -0.088 - 0.024 * i, -0.119),
            0.047 - 0.008 * i,
            28,
        )
    box(s, "air-tally", (0.039, -0.083, -0.081), (0.007, 0.004, 0.005))
    finish(s, "eg-remote-camera", lobby, (3.591, 1.823, 3.802), 0.212)


def eg_plinth(lobby):
    s = skin()
    box(s, "mc-slab", (1.158, -2.068, 0.05), (10.924, 8.778, 0.1), bevel=0.041)
    box(s, "mc-linen", (1.158, -2.068, 0.107), (10.893, 8.748, 0.024), bevel=0.009)
    for x in range(-4, 7):
        box(s, "sb-concrete", (x, -2.068, 0.119), (0.002, 8.748, 0.001))
    for y in range(-6, 3):
        box(s, "sb-concrete", (1.158, y, 0.119), (10.89, 0.002, 0.001))
    # A continuous raised display surface visible below all three bell rims.
    for key, w, d, z, h, b in [
        ("air-night", 7.051, 1.432, 0.193, 0.148, 0.045),
        ("mc-wall", 7.126, 1.504, 0.599, 0.696, 0.049),
        ("mc-light", 7.104, 1.502, 0.951, 0.014, 0.004),
        ("mc-linen", 7.168, 1.559, 0.991, 0.072, 0.018),
    ]:
        box(s, key, (0, 0.036, z), (w, d, h), bevel=b)
    # Behind the third exhibit, the visible dark wall replaces the daylight.
    box(s, "mc-blue", (1.911, 1.615, 2.039), (3.296, 0.123, 3.84), bevel=0.022)
    box(s, "mc-mat", (3.516, 1.158, 2.039), (0.078, 0.901, 3.841))
    box(s, "air-trim", (1.903, 1.541, 0.191), (3.307, 0.014, 0.126))
    for i in range(5):
        box(s, "air-night", (0.33 + 0.658 * i, 1.551, 2.038), (0.003, 0.007, 3.695))
    for x in (-2.55, 0, 2.55):
        for j in range(8):
            a = j * tau / 8
            dx, y, _ = radial(a, 0.606, 0)
            box(s, "eg-trim", (x + dx, y, 1.037), (0.103, 0.028, 0.019), a, 0.004)
            drum(s, "eg-oil", 0.006, 1.046, 1.052, 8, (x + dx, y, 0))
    finish(s, "eg-platform", lobby, plinthMetres=1.027)


def eg_orb(parent):
    # A small clear sphere is partly hidden by the broadcast lower third.
    finishes["eg-globe"] = ("668dae", 0.257, 0.089)
    m = material("eg-globe")
    m.surface_render_method = "DITHERED"
    m.diffuse_color = (*m.diffuse_color[:3], 0.288)
    mc_shader("eg-globe").inputs["Alpha"].default_value = 0.288
    s = skin()
    drum(s, "air-key", 0.044, 0, 0.016, 40, bevel=0.003)
    ring(s, "eg-trim", 0.043, 0.008, 0.0013, 42, 7)
    turn(s, "eg-globe", [(0.051 * cos(t), 0.061 + 0.051 * sin(t)) for t in circle(-pi / 2, pi / 2, 26)], 48)
    # A miniature, decorative silvery launch stack.
    drum(s, "eg-bright", 0.0037, 0.024, 0.061, 20)
    turn(s, "eg-foil", [(0.0037, 0.061), (0.0037, 0.078), (0.003, 0.081), (0, 0.086)], 20)
    for d in (-1, 1):
        box(s, "eg-foil", (d * 0.0044, 0, 0.065), (0.002, 0.0006, 0.006))
    finish(s, "eg-glass-orb", parent, (-0.683, -0.064, 1.083))


def raptor_gallery(root):
    air_materials()
    eg_coating()
    lobby = node("eg-gallery", root, EG_ORIGIN, EG_ANGLE, hideOnInspection=True)
    eg_plinth(lobby)
    eg_window(lobby)
    presenters = node("eg-presenters", root, (0, 0, 0.12), hideOnInspection=True)
    air_counter(presenters, True)
    air_lamps(presenters, 2.203, -2.312)
    air_camera(presenters)
    eg_orb(presenters)
    for g in range(1, 4):
        x = EG_ORIGIN[0] + (g - 2) * 2.55 * cos(EG_ANGLE)
        y = EG_ORIGIN[1] + (g - 2) * 2.55 * sin(EG_ANGLE)
        pivot = node(
            "eg-exhibit-" + str(g),
            root,
            (x, y, 1.027),
            EG_ANGLE,
            generation=g,
            inspectionOffset=[(g - 2) * 1.66 - x, -1.027, y],
            inspectionTurn=[0, -EG_ANGLE, 0],
        )
        eg_bell(pivot, g)
        if g == 3:
            eg_three(pivot)
        else:
            eg_early(pivot, g)
            eg_junctions(pivot, g)
            eg_looms_close(pivot, g)
        if g > 1:
            eg_compare_serial(pivot, g)
