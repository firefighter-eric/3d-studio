"""The single-presenter office view at 00:23:14. Z up, on-air view along +Y.
The seams, monitor silhouettes and laptop are visible. Room depth, workstation
count and the floor outside that framing are inferred, not a surveyed office.
"""


def air_office(root):
    room = node("air-booth", root, (0, 0, 0.12), hideOnInspection=True)
    s = skin()
    box(s, "mc-floor", (0, 6.17, -0.061), (11.64, 8.94, 0.118), bevel=0.012)
    for j in range(23):
        x = (j - 11) * 0.496
        box(s, "mc-mat", (x, 6.17, -0.001), (0.0024, 8.94, 0.002))
        for i in range(8):
            y = 2.16 + 1.04 * i + 0.26 * (j % 2)
            box(s, "mc-mat", (x + 0.247, y, -0.001), (0.491, 0.004, 0.002))
    # The two narrow vertical joints in the glass flank the presenter.
    edges = [-4.22, -3.436, -2.647, -1.86, -1.075, -0.287, 0.594, 1.493, 2.402, 3.31, 4.22]
    for a, b in zip(edges, edges[1:]):
        x = (a + b) / 2
        box(s, "mc-glass", (x, 1.723, 1.401), (b - a - 0.003, 0.012, 2.74))
        for z in (0.024, 2.782):
            box(s, "mc-profile", (x, 1.723, z), (b - a, 0.051, 0.061), bevel=0.006)
        box(s, "air-trim", (a, 1.723, 1.402), (0.0034, 0.014, 2.738))
    for d in (-1, 1):
        box(s, "mc-wall", (4.532 * d, 1.737, 1.412), (0.624, 0.125, 2.824))
        box(s, "mc-monitor", (4.222 * d, 1.695, 1.439), (0.036, 0.105, 2.878))
        for i in range(2):
            x = (5.078 + 0.492 * i) * d
            box(s, "mc-glass", (x, 1.732, 1.373), (0.489, 0.016, 2.728))
            box(s, "mc-profile", (x, 1.732, 2.768), (0.493, 0.066, 0.07))
        for z in (0.132, 2.338):
            box(s, "mc-profile", (5.708 * d, 1.734, z), (0.154, 0.065, 0.092), bevel=0.012)
        rod(s, "mc-profile", (4.98 * d, 1.655, 1.086), (4.98 * d, 1.655, 1.64), 0.017, 14)
        for z in (1.154, 1.578):
            rod(s, "mc-profile", (4.98 * d, 1.655, z), (4.98 * d, 1.75, z), 0.014, 12)
    box(s, "mc-wall", (0, 1.753, 2.968), (11.64, 0.221, 0.284))
    box(s, "mc-mat", (0, 1.744, 2.817), (11.64, 0.239, 0.016))
    finish(s, "air-seams", room, glazing=10)

    s = skin()
    # An open aisle separates the monitor rows on the left from the
    # glazed corner room. Keep its long sight line clear behind the desk.
    for i in range(11):
        x = (i - 5) * 1.023
        box(s, "mc-glass", (x, 10.547, 1.47), (1.004, 0.016, 2.903))
        box(s, "mc-monitor", (x - 0.512, 10.547, 1.484), (0.048, 0.117, 2.968))
        for z in (0.097, 2.471, 2.923):
            box(s, "mc-profile", (x, 10.547, z), (1.04, 0.117, 0.081))
        box(s, "mc-blind", (x, 10.491, 2.765), (1, 0.028, 0.414))
        rod(s, "seal", (x - 0.52, 10.449, 2.595), (x + 0.52, 10.449, 2.595), 0.026, 14)
    box(s, "mc-wall", (-3.108, 10.374, 1.476), (3.774, 0.166, 2.952))
    box(s, "mc-wall", (-1.286, 10.399, 2.58), (2.94, 0.192, 0.666))
    for d in (-1, 1):
        x = d * 5.698
        box(s, "mc-wall", (x, 6.14, 0.217), (0.131, 8.764, 0.433))
        box(s, "mc-wall", (x, 6.14, 2.852), (0.131, 8.764, 0.318))
        for k in range(7):
            y = 2.437 + k * 1.246
            box(s, "mc-glass", (x, y, 1.576), (0.015, 1.232, 2.26))
            box(s, "mc-profile", (x, y - 0.621, 1.573), (0.102, 0.048, 2.348))
        for i in range(2):
            sb_line(
                s,
                "mc-wall",
                (x - 0.16 * d, 2.097 + 4.179 * i, 0.108),
                (x - 0.16 * d, 5.112 + 4.179 * i, 2.864),
                0.156,
            )
        for i in range(3):
            box(s, "mc-wall", (x - 0.131 * d, 1.87 + 4.219 * i, 1.514), (0.263, 0.271, 3.027), bevel=0.023)
    # Flat screen and angled partition at the far wall.
    for x, y, a, tile in [(-4.098, 10.204, 0.172, 1), (-1.713, 10.083, 1.105, 3), (3.405, 10.32, 0, 5)]:
        width = 0.624 if tile == 3 else 1.152
        box(s, "mc-monitor", (x, y, 1.572), (width + 0.034, 0.098, width * 0.5625 + 0.041), a, 0.014)
        p = skin()
        mc_plane(p, "mc-screen", x + 0.05 * sin(a), y - 0.05 * cos(a), 1.572, width, width * 0.5625, a)
        mc_uv(finish(p, "air-wall-feed-" + str(tile), room), [tile])
    box(s, "mc-wall", (-2.336, 9.726, 2.544), (2.193, 0.333, 1.133))
    for x in (-1.21, 5.076):
        box(s, "mc-wall", (x, 9.96, 1.488), (0.163, 0.51, 2.976))
    # Stepped soffit and dark rail over the shorter meeting-room frontage.
    box(s, "mc-profile", (2.113, 6.288, 1.923), (6.053, 0.093, 0.031), 0.207)
    box(s, "mc-wall", (2.11, 6.298, 2.096), (6.018, 0.077, 0.324), 0.207)
    # Perforated roller shades before the daylit rear glazing.
    for j in range(6):
        x = 0.011 + j * 1.023
        box(s, "mc-linen", (x, 10.572, 1.622), (0.992, 0.012, 2.384))
        for k in range(12):
            box(s, "mc-slab", (x + (k - 5.5) * 0.078, 10.56, 1.63), (0.011, 0.003, 2.34))
        box(s, "mc-blind", (x, 10.486, 0.664), (1, 0.022, 1.16))
    for j in range(5):
        y = 6.271 + 0.884 * j
        box(s, "mc-glass", (-0.806, y, 1.135), (0.012, 0.874, 2.208))
        box(s, "mc-monitor", (-0.806, y - 0.442, 1.123), (0.082, 0.04, 2.245))
        for z in (0.03, 2.27):
            box(s, "mc-profile", (-0.806, y, z), (0.08, 0.913, 0.063))
    for j in range(7):
        x = -0.396 + 0.834 * j
        y = 5.846 + 0.21 * x
        a = 0.207
        box(s, "mc-glass", (x, y, 1.138), (0.839, 0.014, 2.197), a)
        box(s, "mc-monitor", (x + 0.417, y + 0.088, 1.123), (0.036, 0.081, 2.246), a)
        for z in (0.03, 2.27):
            box(s, "mc-profile", (x, y, z), (0.861, 0.081, 0.069), a)
        if j in (2, 3):
            u = 0.341 if j == 2 else -0.341
            rod(s, "mc-profile", (x + u, y - 0.071, 1.028), (x + u, y - 0.071, 1.46), 0.014, 16)
            for z in (1.054, 1.427):
                rod(s, "mc-profile", (x + u, y - 0.077, z), (x + u, y + 0.089, z), 0.013, 14)
    box(s, "mc-mat", (2.1, 6.293, 2.626), (6.101, 0.061, 0.651), 0.207)
    box(s, "mc-floor", (-0.806, 8.073, 2.62), (0.116, 4.624, 0.656))
    for y in (2.338, 5.603, 9.426):
        box(s, "mc-wall", (0, y, 3.012), (11.64, 0.183, 0.188))
        for x in range(-4, 5, 2):
            for u in (-0.71, 0.71):
                rod(s, "seal", (x + u, y, 2.746), (x + u, y, 3.017), 0.004, 9)
            box(s, "mc-profile", (x, y, 2.735), (1.854, 0.096, 0.054), bevel=0.012)
            box(s, "mc-light", (x, y, 2.712), (1.819, 0.084, 0.032), bevel=0.008)
    finish(s, "air-corridor", room)
    desks = node("air-edits", room, consoles=6, chairs=14)
    desk = mc_console(desks)
    seat = mc_chair(desks, "sb-zinc")
    for slot in desk.material_slots:
        if slot.material == material("mc-linen"):
            slot.material = material("air-night")
    for j in range(6):
        x, y = -4.004 + 2.012 * (j % 2), 3.358 + 2.543 * (j // 2)
        console = desk if not j else node("air-work-" + str(j), desks, data=desk.data)
        display = mc_displays(desks, j)
        for obj in (display, console):
            obj.location = (x, y, 0)
            obj.rotation_euler.z = pi
        chair = seat if not j else node("air-editor-" + str(j), desks, data=seat.data)
        chair.location = (x + 0.082 * cos(2 * j), y + 0.914, 0)
        chair.rotation_euler.z = pi + 0.246 * sin(3.7 * j)
    s = skin()
    box(s, "air-key", (2.296, 8.63, 0.716), (4.081, 1.183, 0.069), bevel=0.033)
    for d in (-1, 1):
        x = 2.296 + d * 1.513
        box(s, "mc-monitor", (x, 8.63, 0.353), (0.096, 0.812, 0.686), bevel=0.039)
        box(s, "mc-profile", (x, 8.63, 0.033), (0.479, 0.981, 0.066), bevel=0.021)
        for j in range(4):
            x = 1.086 + 0.833 * j
            node(
                "air-meeting-" + str(j + 5 + 4 * d),
                desks,
                (x, 8.63 + d * 0.986, 0),
                pi * (d + 1) / 2 + 0.113 * cos(j * 2 + d),
                data=seat.data,
            )
            drum(s, "air-anodised", 0.049, 0.749, 0.757, 24, (x, 8.627 + d * 0.153, 0))
            drum(s, "air-hood", 0.041, 0.753, 0.758, 24, (x, 8.627 + d * 0.153, 0))
    finish(s, "air-meeting-table", room)


def webcast_studio(root):
    air_materials()
    air_office(root)
    set_floor = node("air-stage", root, (0, 0, 0.12))
    s = skin()
    box(s, "mc-mat", (0, -1.878, -0.062), (7.92, 7.151, 0.116), bevel=0.024)
    box(s, "air-key", (0, -1.878, -0.005), (7.884, 7.119, 0.01), bevel=0.004)
    for d in (-1, 1):
        box(s, "air-anodised", (d * 3.796, -1.878, 0.014), (0.197, 7.116, 0.037), bevel=0.012)
        for j in range(15):
            for u in (-0.066, 0.066):
                drum(s, "mc-profile", 0.009, 0.027, 0.035, 10, (d * 3.796 + u, -5.063 + 0.451 * j, 0))
        for x, y in [(0.306, 0.56), (1.188, -2.256)]:
            box(s, "sb-warm", (d * x, y, 0.0011), (0.091, 0.023, 0.002))
            box(s, "sb-warm", (d * (x - 0.034), y + 0.036, 0.0011), (0.023, 0.089, 0.002))
    finish(s, "air-platform", set_floor)
    air_counter(set_floor)
    air_camera(set_floor)
    air_lamps(set_floor, 2.203, -2.312)
