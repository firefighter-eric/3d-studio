"""Double skins for the September 2023 TT14. Only the exterior and exposed assembly faces are depicted."""


def tt14_rails(parent, name, lo, hi):
    group = node(name, parent)
    s = skin()
    # Constant angular phase on the two halves keeps the visible records
    # of the internal longitudinal members aligned when the tank is lifted.
    length = hi - lo
    mid = (lo + hi) / 2
    plate(s, "tt14-inner", 0, 4.469, mid, 0.205, length, 0.024, 0.006)
    for d in (-1, 1):
        plate(s, "test-grey", 0, 4.418, mid, 0.017, length - 0.007, 0.093, 0.004, d * 0.056)
    plate(s, "test-alloy", 0, 4.368, mid, 0.138, length - 0.01, 0.018, 0.003)
    for j in range(round((length - 0.09) / 0.116) + 1):
        level = lo + 0.048 + j * (length - 0.096) / round((length - 0.09) / 0.116)
        for d in (-1, 1):
            bolt(s, "tt14-witness", 0, 4.493, level, 0.012, 0.016, d * 0.081, 9)
            bolt(s, "test-tack", 0, 4.443, level, 0.012, 0.019, d * 0.08, 7)
    for i in range(24):
        a = tau * (i + 0.5) / 24
        if not i:
            src = finish(s, name + "-1", group, az=a)
        else:
            linked(src, group, name + "-" + str(i + 1)).rotation_euler.z = a


def tt14_inside(parent, z, depth, upper):
    # The inside of the formed head is visible in the assembly view.
    # Offset from the outside by a small display thickness.
    s = skin()
    profile = [(0, depth - 0.04), (0.77, depth - 0.043)]
    for t in circle(1.393, 0, 32):
        profile.append((4.454 * cos(t), (depth - 0.026) * sin(t)))
    profile.append((4.479, 0.001))
    turn(s, "tt14-inner", profile, 192)
    ring(s, "test-weld", 0.793, depth - 0.065, 0.014, 108)
    ring(s, "test-grey", 4.448, 0.013, 0.016, 192)
    for i in range(16):
        a = tau * i / 16
        tube(
            s,
            "test-weld",
            [radial(a, 4.454 * cos(t), (depth - 0.027) * sin(t)) for t in circle(0, 1.39, 32)],
            0.008,
            6,
        )
    part = finish(s, "tt14-vault" if upper else "tt14-basin", parent, (0, 0, z))
    if not upper:
        part.rotation_euler.x = pi


def tt14_stock(parent, upper):
    s = skin()
    if upper:
        pierced_course(s, "tt14-bright", 5.487, 7.316, [(-pi / 2, 6.4, 0.082, 0.046, False)])
        slots = [(pi / 4 + i * pi / 2, 8.535, 0.067, 0.094, True) for i in range(4)]
        pierced_course(s, "tt14-finish", 7.316, 9.135, slots)
        edges = [(5.487, -1), (9.135, 1)]
        joints = [7.316]
        seams = [(pi / 2, 7.601, 9.128), (0.043, 5.507, 7.268)]
        rings = [7.557, 7.64]
        tt14_rails(parent, "tt14-high-rails", 5.493, 7.503)
    else:
        pierced_course(s, "tt14-bright", 0, 1.829)
        pierced_course(s, "tt14-cold", 1.829, 3.658)
        pierced_course(s, "tt14-finish", 3.658, 5.481, [(0, 4.57, 0.416, 0.344, False)])
        edges = [(0, -1), (5.481, 1)]
        joints = [1.829, 3.658, 5.481]
        seams = [(-2.109, 0.015, 1.819), (0.976, 1.847, 3.639), (3.434, 3.686, 5.454)]
        rings = [2.701, 2.777, 3.025]
        tt14_rails(parent, "tt14-low-rails", 3.079, 5.454)
    for h, d in edges:
        turn(s, "tt14-hem", [(4.494, h), (4.476, h)][::d], 288, smooth=False)
    for h in joints:
        band(s, "test-grey", 4.502, h - 0.022, 0.033, 288)
        ring(s, "test-alloy", 4.494, h, 0.015, 224)
        ring(s, "stretch-join", 4.5, h - 0.023, 0.006, 224)
    for h in rings:
        band(s, "stretch-join", 4.504, h, 0.041, 288)
        ring(s, "tt14-witness", 4.505, h, 0.009, 224)
        ring(s, "tt14-hem", 4.501, h + 0.021, 0.006, 224)
    for a, low, high in seams:
        band(s, "test-grey", 4.503, (low + high) / 2, high - low, 4, (a - 0.002, a + 0.002))
        n = round((high - low) / 0.067)
        for j in range(n):
            h = low + (high - low) * (j + 0.5) / n
            for d in (-1, 1):
                plate(s, "test-weld", a, 4.504, h, 0.101, 0.021, 0.012, 0.003, d * 0.083)
                plate(s, "test-grey", a, 4.511, h, 0.082, 0.012, 0.007, 0.002, d * 0.076)
    stock = finish(s, "tt14-upper-stock" if upper else "tt14-low-stock", parent)
    smooth_course(stock, s)
