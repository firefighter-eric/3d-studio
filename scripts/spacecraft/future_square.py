"""Dark, scalloped nine-bell base of the alternate 2010 three-by-three study."""


def square_apron(first):
    # Start round at the upper flange, flare to a rounded square at the four
    # corners and cut the short reveals that show up in the elevation.
    def section(q, dr=0):
        row = []
        for j in range(192):
            a = tau * j / 192
            x, y = sin(a), -cos(a)
            blend = min(1, (1 - q) * 1.75)
            super_r = 1.793 / (abs(x) ** 4.71 + abs(y) ** 4.71) ** (1 / 4.71)
            radius = 1.811 * (1 - blend) + super_r * blend + dr
            cut = max(0, min(1, (0.192 - min(abs(x), abs(y))) * 19))
            bottom = 1.041 + 0.831 * cut
            z = bottom + (3.646 - bottom) * q
            row.append((x * radius, y * radius, z))
        return row

    s = skin()
    for key, dr in (("carbon-satin", 0), ("aft-felt", -0.062)):
        rows = [section(t, dr) for t in (0, 0.021, 0.067, 0.169, 0.28, 0.337, 0.418, 0.55, 0.97, 1)]
        loft(s, key, rows if dr == 0 else rows[::-1])
    loft(s, "engine-alloy", [section(0, -0.062), section(0)])
    loft(s, "seal", [section(1), section(1, -0.062)])
    for q, w in ((0.027, 0.026), (0.306, 0.012), (0.976, 0.016)):
        edge = section(q, 0.006)
        tube(s, "engine-alloy", edge + [edge[0]], w, 8)
    for i in range(4):
        for j in (-1, 0, 1):
            u = i * 48 + 24 + 7 * j
            path = [section(t, 0.004)[u] for t in (0.111, 0.337, 0.418, 0.55, 0.91)]
            tube(s, "titanium", path, 0.023 if not j else 0.014)
            for q in (0.126, 0.785):
                rod(s, "steel", section(q)[u], section(q, 0.043)[u], 0.022, 7)
    turn(s, "carbon-satin", [(1.795, 3.564), (1.816, 3.612), (1.816, 5.543), (1.803, 5.672)], 180)
    for z in (3.711, 5.39, 5.616):
        band(s, "engine-alloy", 1.819, z, 0.043, 180)
    for i in range(32):
        a = i * tau / 32
        if i % 4 == 1:
            hatch(s, a, 4.812, 0.308, 0.541, 1.816, "carbon-satin")
        for z in (3.713, 5.583):
            bolt(s, "titanium", a, 1.817, z, 0.016, 0.012)
    finish(s, "black-square-apron", first)
    # The first ~42% of the skirt retains its rounded square cross-section.
    return section(0, -0.063)


def nine_small_lower(root):
    first = short_nine_lower(root)
    pitch = 1.069
    layout = [((x * pitch, y * pitch, 0), 0 if y <= 0 else pi) for y in (-1, 0, 1) for x in (-1, 0, 1)]
    motors(first, "merlin-1d", layout)
    s = skin()
    edge = square_apron(first)
    loft(s, "aft-felt", [[(x, y, z) for x, y, _ in edge] for z in (1.91, 1.941)], caps=True)
    for pos, _ in layout:
        ring(s, "titanium", 0.451, 1.89, 0.027, 48, 7, pos)
        rod(s, "engine-alloy", (pos[0], pos[1], 1.70001), (pos[0], pos[1], 1.918), 0.131, 14)
    for i in range(4):
        a = i * pi / 2
        rod(s, "engine-alloy", radial(a, 0.516, 1.866, -1.453), radial(a, 0.516, 1.866, 1.453), 0.053, 16)
        for dx in (-1, 1):
            rod(
                s, "steel", radial(a, 0.521, 1.852, dx * 1.21), radial(a, 1.318, 1.905, dx * 0.541), 0.023, 10
            )
    finish(s, "square-backplate", first)
    return first


def study_1d(root):
    nine_small_lower(root)
    short_nine_shell(root)
