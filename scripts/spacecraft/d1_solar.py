"""Eight rigid photovoltaic panels visible in COTS 2+ approach photographs."""

finishes.update(
    {
        "pv-indigo": ("242744", 0.281, 0.311),
        "pv-night": ("20253e", 0.307, 0.286),
        "pv-azure": ("2e3754", 0.329, 0.288),
        "pv-silicon": ("282d4f", 0.353, 0.325),
        "pv-terminal": ("d5a967", 0.677, 0.306),
        "pv-tab": ("927344", 0.493, 0.411),
        "pv-film": ("735532", 0.566, 0.365),
        "d1-back": ("5f6266", 0.288, 0.449),
    }
)

WING_AXIS = 1.462
WING_ROOT = 1.936
PANEL_PITCH = 1.59
PANEL_WIDTH = 1.544


def dragon_cell(s, paint, x, z, dx, dz):
    # Clipped silicon corners expose the square welded contacts.
    rows = []
    for y, h, b in [(-0.0177, 0, 0.0075), (-0.0198, 0.0005, 0.0075), (-0.0206, 0.0013, 0.007)]:
        a, c = dx - h, dz - h
        rows.append(
            [
                (x + i, y, z + k)
                for i, k in (
                    (a - b, c),
                    (-a + b, c),
                    (-a, c - b),
                    (-a, -c + b),
                    (-a + b, -c),
                    (a - b, -c),
                    (a, -c + b),
                    (a, c - b),
                )
            ]
        )
    loft(s, paint, rows, smooth=False, caps=True)


def dragon_panel(parent):
    s = skin()
    box(s, "brushed-aluminium", origin, (PANEL_WIDTH, 0.029, 1.94), bevel=0.008)
    box(s, "pv-film", (0, -0.014, 0), (1.529, 0.008, 1.924), bevel=0.002)
    box(s, "d1-back", (0, 0.015, 0), (1.518, 0.006, 1.915), bevel=0.003)
    # The dark sections are interrupted by hinge tabs, two central links and
    # four square hold-downs. Their positions alternate across the centerline.
    colors = ("pv-indigo", "pv-azure", "pv-night", "pv-silicon", "pv-indigo", "pv-night")
    count = 0
    for i in range(16):
        x = (i - 7.5) * 0.09525
        for j in range(20):
            z = (j - 9.5) * 0.0958
            clamp = i in (3, 12) and j in (5, 14)
            bus = (i in (0, 1, 2, 13, 14, 15) and j in (9, 10)) or (i, j) in ((5, 9), (10, 10))
            if clamp or bus:
                box(s, "pv-tab", (x, -0.019, z), (0.094, 0.005, 0.094), bevel=0.002)
                if clamp:
                    bolt(s, "brass", 0, 0.019, z, 0.039, 0.008, x, 28)
                    bolt(s, "seal", 0, 0.027, z, 0.027, 0.002, x, 24)
                    bolt(s, "titanium", 0, 0.029, z, 0.018, 0.007, x, 6)
                    bolt(s, "engine-alloy", pi, 0.015, z, 0.028, 0.009, -x, 24)
                else:
                    for d in (-1, 1):
                        box(s, "pv-terminal", (x + d * 0.024, -0.022, z), (0.0023, 0.002, 0.091))
            else:
                dragon_cell(s, colors[(i * 3 + 13 * j + i * j) % 6], x, z, 0.0468, 0.0471)
                count += 1
            if i and j:
                box(s, "pv-terminal", (x - 0.047625, -0.0202, z - 0.0479), (0.011, 0.0019, 0.011))
        for m in (-1, 1):
            box(s, "latch-alloy", (x, 0.018, 0.937 * m), (0.058, 0.003, 0.012))
    for side in (-1, 1):
        x = side * 0.739
        box(s, "pv-terminal", (x, -0.0198, 0), (0.054, 0.008, 0.341), bevel=0.004)
        box(s, "steel", (x, 0.024, 0), (0.060, 0.017, 0.284), bevel=0.005)
        for z in (-0.18, 0.18):
            bolt(s, "titanium", 0, 0.021, z, 0.011, 0.008, x, 8)
        for h in (-0.922, 0.922):
            box(s, "latch-alloy", (x, 0.019, h), (0.021, 0.007, 0.072))
    # A rear perimeter frame and light longitudinal seams are visible from the trunk.
    for j in range(4):
        box(s, "latch-alloy", (0, 0.019, (j - 1.5) * 0.465), (1.49, 0.004, 0.005))
    return finish(
        s, "photovoltaic-panel-1", parent, (PANEL_WIDTH / 2, 0, 0), cellRows=20, cellColumns=16, cells=count
    )


def dragon_hinge(s, x):
    rod(s, "titanium", (x, 0, -0.093), (x, 0, 0.093), 0.027, 24)
    for d in (-1, 1):
        for k in range(3):
            z = (k - 1) * 0.051
            if (k == 1) == (d == 1):
                box(s, "brushed-aluminium", (x + d * 0.056, -0.013, z), (0.106, 0.031, 0.047), bevel=0.008)
                rod(s, "steel", (x, 0, z - 0.022), (x, 0, z + 0.022), 0.034, 28)
                for off in (0.053, 0.089):
                    bolt(s, "titanium", 0, 0.029, z, 0.011, 0.007, x + d * off)
        path = [
            (x + d * 0.173, -0.023, d * 0.098),
            (x + d * 0.029, -0.023, d * 0.098),
            (x + d * 0.012, -0.036, d * 0.095),
            (x - d * 0.061, -0.026, d * 0.095),
        ]
        pipe(s, "pv-terminal", path, 0.006, 9)


def dragon_wings(trunk):
    star = node("solar-pivot-starboard", trunk, (WING_ROOT, 0, WING_AXIS), articulation="solar-array")
    wing = node("array-starboard", star)
    master = dragon_panel(wing)
    s = skin()
    for i in range(1, 4):
        part = linked(master, wing, "photovoltaic-panel-" + str(i + 1))
        part.location.x += i * PANEL_PITCH
        dragon_hinge(s, part.location.x - PANEL_PITCH / 2)
    rod(s, "steel", (-0.157, 0, 0), (0.041, 0, 0), 0.105, 48)
    rod(s, "engine-alloy", (-0.071, 0, 0), (-0.029, 0, 0), 0.133, 48)
    for m in (-1, 1):
        box(s, "latch-alloy", (0.053, 0.027 * m, 0), (0.115, 0.039, 0.16), bevel=0.009)
        for t in (-0.07, 0.07):
            rod(s, "steel", (0.091, -0.054, t), (0.091, 0.054, t), 0.011, 12)
    finish(s, "wing-fold-hinges", wing)
    port = node("solar-pivot-port", trunk, (-WING_ROOT, 0, WING_AXIS), articulation="solar-array")
    linked(wing, port, "array-port").rotation_euler.y = pi
