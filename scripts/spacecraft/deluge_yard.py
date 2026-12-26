"""Pad 2 service yard as seen behind the tower in Flight 16.

All positions are visual estimates relative to the local slab. Pipe ends
disappear into covers. They do not describe the process inside the plant.
"""

dy_bed = 0.191
dy_west = [-10.51 + 4.337 * i for i in range(5)]
dy_east = [18.132 + 4.36 * i for i in range(6)]


def dy_banks(root):
    bank = node("dy-vessels", root)
    first = node("dy-five", bank)
    second = node("dy-six", bank)
    proto = yard_horizontal(first)
    proto["part"] = "dy-shell-01"
    for i, x in enumerate(dy_west + dy_east):
        owner = first if i < 5 else second
        pos = (x, -16.51 if i < 5 else -16.34, dy_bed)
        if i:
            unit = sb_link(proto, owner, "dy-shell", i + 1, pos)
        else:
            unit = proto
            unit.location = pos
        unit.scale = (0.532, 0.663, 0.555) if i < 5 else (0.542, 0.549, 0.543)

    bottles = node("dy-standing", root)
    template = yard_upright(bottles)
    # Silhouettes in the long-lens view. The two pairs stand by a
    # short rack. Top rails, hatch lips and lower shoes follow each shell.
    for i, (x, y, h, k) in enumerate(
        [
            (18.88, 14.583, 0.631, 0.657),
            (24.743, 14.583, 0.631, 0.657),
            (36.736, 14.624, 0.443, 0.548),
            (41.709, 14.624, 0.443, 0.548),
        ]
    ):
        if i:
            o = sb_link(template, bottles, "dy-pair", i + 1, (x, y, dy_bed), pi)
        else:
            o = template
            o["part"] = "dy-pair-01"
            o.location = (x, y, dy_bed)
            o.rotation_euler.z = pi
        o.scale = (k, k, h)
    drums = node("dy-receivers", root)
    for i, x in enumerate(dy_west):
        u = sb_link(template, drums, "dy-cap", i + 1, (x, 5.222, dy_bed), pi)
        u.scale = (0.519, 0.519, 0.291)

    # Mixed-height gallery behind the short tanks. End supports close
    # the last span rather than hanging a beam beyond the last column.
    line = node("dy-header", root)
    source = yard_header(line)
    source.location = (18.69, 7.148, dy_bed)
    source.scale = (0.954, 0.874, 0.744)
    for j in range(1, 4):
        sb_link(source, line, "dy-bay", j, (18.69 + 9.54 * j, 7.148, dy_bed))
    s = skin()
    for y in (5.074, 9.222):
        box(s, "sb-concrete", (52.08, y, dy_bed + 0.331), (1.28, 1.311, 0.662), bevel=0.028)
        sb_line(s, "sb-flange", (52.08, y, 0.794), (52.08, y, 6.034), 0.323, 0.298, True)
    for z in (1.437, 3.408, 5.763):
        sb_line(s, "sb-primer", (52.08, 4.909, z), (52.08, 9.5, z), 0.279, 0.302, True)
    for x in (13.926, 52.079):
        for n in range(4):
            y = 7.148 + (n - 1.5) * 0.954
            edge = x + (1.323 if x > 20 else -1.323)
            pipe(
                s,
                "yard-band" if n % 2 else "yard-wrap",
                [(x, y, 5.98), (edge, y, 5.98), (edge, y, 4.851), (edge, y, 0.77)],
                0.199,
                14,
            )
        box(s, "sb-concrete", (edge, 7.148, 0.523), (0.959, 4.2, 0.671), bevel=0.033)
    finish(s, "dy-end-supports", root)


def dy_valve(parent):
    # One removable cartridge on each exposed bend. Coaxial bonnet,
    # hex nuts, raised spoked wheel and two cast lifting tabs.
    s = skin()
    for d in (-1, 1):
        rod(s, "yard-grey", (0, 0.238 * d, 0), (0, 0.817 * d, 0), (0.389, 0.286), 22)
        for j in range(2):
            y = d * (0.486 + 0.111 * j)
            rod(s, "yard-lid" if j == 0 else "sb-shoe", (0, y - 0.045, 0), (0, y + 0.045, 0), 0.467, 32)
        for k in range(12):
            a = tau * k / 12
            x, z = 0.415 * sin(a), 0.415 * cos(a)
            rod(s, "sb-shadow", (x, d * 0.416, z), (x, d * 0.694, z), 0.023, 8)
            for y in (0.414, 0.659):
                rod(s, "sb-rail", (x, d * y, z), (x, d * (y + 0.051), z), 0.039, 6)
    turn(
        s,
        "sb-shoe",
        [
            (0, -0.381),
            (0.078, -0.381),
            (0.286, -0.327),
            (0.398, -0.206),
            (0.417, 0.1),
            (0.38, 0.221),
            (0.278, 0.43),
            (0.262, 0.532),
        ],
        36,
    )
    for key, r, z, h in (
        ("sb-primer", 0.332, 0.47, 0.122),
        ("yard-grey", 0.302, 0.592, 0.071),
        ("sb-flange", 0.263, 0.663, 0.214),
        ("sb-rail", 0.116, 0.874, 0.202),
        ("sb-primer", 0.074, 1.041, 0.214),
    ):
        drum(s, key, r, z, z + h, 22, bevel=0.012)
    for i in range(8):
        drum(s, "sb-zinc", 0.029, 0.581, 0.691, 6, radial(i * pi / 4, 0.291, 0))
    ring(s, "yard-blush", 0.363, 1.212, 0.032, 42, 9)
    for i in range(5):
        rod(s, "yard-blush", (0, 0, 1.121), radial(tau * i / 5, 0.359, 1.212), 0.024, 9)
    for d in (-1, 1):
        box(s, "sb-shoe", (0.295 * d, 0, 0.287), (0.079, 0.38, 0.093), bevel=0.016)
        box(s, "sb-shoe", (0.295 * d, 0, 0.353), (0.079, 0.334, 0.053))
    return finish(s, "dy-valve-01", parent)


def dy_necks(parent):
    # Compact returns at the tank ends. Preserve the section of the tube
    # while its tangent rotates through a quarter-circle.
    group = node("dy-necks", parent)
    s = skin()
    for dist in (-1, 1):
        x = dist * 1.491
        box(s, "sb-concrete", (x, 0, 0.365), (0.509, 1.963, 0.729), bevel=0.042)
    box(s, "yard-black", (0, -0.208, 0.159), (2.953, 1.503, 0.318), bevel=0.031)
    sb_walk(s, 0, -0.219, 0.342, 2.788, 1.44, "", True)
    for j in range(2):
        x = -0.594 + j * 1.196
        pipe(
            s,
            "yard-wrap" if not j else "sb-zinc",
            [(x, 1.563, 2.266), (x, 0.026, 2.266), (x, -0.323, 1.791), (x, -0.323, 0.289)],
            0.216 if j == 1 else 0.249,
            20,
        )
        for y in (0.342, 0.448, 1.063):
            rod(s, "yard-band", (x, y, 2.266), (x, y + 0.064, 2.266), 0.335, 22)
        for z in (1.394, 1.475, 0.694):
            drum(s, "sb-rail", 0.327, z, z + 0.069, 24, (x, -0.323, 0))
        ring(s, "yard-blush" if j else "yard-sign", 0.242, 1.65, 0.032, 16, 8, (x, -0.323, 0))
    source = finish(s, "dy-return-01", group)
    for i, x in enumerate(dy_west + dy_east):
        at = (x, -35.578 if i < 5 else -32.394, dy_bed)
        if not i:
            source.location = at
        else:
            sb_link(source, group, "dy-return", i + 1, at)


def dy_frame(owner):
    # Open, two-level rack with diagonal knee braces and a landing.
    s = skin()
    box(s, "sb-concrete", (0, 0, 0.156), (6.547, 7.627, 0.312), bevel=0.03)
    for d in (-1, 1):
        x = 3.014 * d
        for y in (-3.369, 3.369):
            box(s, "sb-flange", (x, y, 0.377), (0.697, 0.677, 0.132), bevel=0.015)
            for k in (-1, 1):
                for m in (-1, 1):
                    drum(s, "sb-cap", 0.042, 0.431, 0.523, 6, (x + 0.279 * k, y + 0.267 * m, 0))
            sb_line(s, "sb-primer", (x, y, 0.429), (x, y, 7.376), 0.279, 0.273, True)
            for z in (3.548, 7.112):
                sb_line(s, "sb-flange", (x, y, z - 1.164), (x, y * 0.641, z), 0.158, 0.145)
        for z in (3.446, 7.183):
            sb_line(s, "sb-flange", (x, -3.731, z), (x, 3.731, z), 0.218, 0.341, True)
        for z in (0.715, 3.664):
            sb_line(s, "sb-primer", (x, -3.369, z), (x, 3.369, z + 2.729), 0.095, 0.099)
            sb_line(s, "sb-primer", (x, 3.369, z), (x, -3.369, z + 2.729), 0.095, 0.099)
    for y in (-3.369, 3.369):
        for z in (0.637, 3.43, 7.176):
            sb_line(s, "sb-flange", (-3.124, y, z), (3.124, y, z), 0.236, 0.298, True)
    sb_walk(s, 0, 0, 7.396, 6.138, 7.19, "rl")
    sb_walk(s, 0, 0, 3.628, 1.481, 7.257, "rl")
    sb_ladder(s, 3.196, 0, 0.336, 7.062, 0.544, False)
    for k in (-1, 1):
        x = k * 1.868
        for z in (1.656, 4.658):
            for y in (-3.093, 3.093):
                box(
                    s,
                    "sb-concrete" if z < 2 else "sb-flange",
                    (x, y, z - 0.791),
                    (0.887, 0.466, 0.963 if z < 2 else 0.346),
                    bevel=0.063,
                )
                if z > 2:
                    sb_line(
                        s, "sb-shoe", (x - 1.144, y, z - 0.672), (x + 1.144, y, z - 0.672), 0.302, 0.326, True
                    )
            for y in (-3.728, 0.838):
                rod(s, "sb-rail" if k > 0 else "yard-lid", (x, y, z), (x, y + 2.89, z), 0.271, 20)
                for dy in (0.163, 0.29, 2.743):
                    rod(s, "yard-grey", (x, y + dy, z), (x, y + dy + 0.083, z), 0.337, 26)
            for i in (-1, 1):
                pipe(
                    s,
                    "yard-grey",
                    [
                        (x + 0.087 * k, 2.211 * i, z),
                        (x + 0.653 * k, 1.697 * i, z + 0.414),
                        (x + 0.653 * k, 0.414 * i, z + 0.975),
                        (x + 0.653 * k, 0.414 * i, z + 1.513),
                    ],
                    0.075,
                    12,
                )
                drum(s, "sb-shoe", 0.146, z + 1.491, z + 1.586, 16, (x + 0.653 * k, 0.414 * i, 0))
    return finish(s, "dy-rack-01", owner)


def dy_west_racks(root):
    rack = node("dy-racks", root)
    source = dy_frame(rack)
    valves = node("dy-valves", root)
    valve = dy_valve(valves)
    n = 0
    for i in range(3):
        x = -47.898 + i * 7.543
        for j in range(5):
            y = -17.708 + j * 7.884
            at = (x, y, dy_bed)
            if i or j:
                sb_link(source, rack, "dy-rack", i * 5 + j + 1, at)
            else:
                source.location = at
            for d in (-1, 1):
                for z in (1.656, 4.658):
                    pos = (x + 1.868 * d, y, z + dy_bed)
                    if n:
                        sb_link(valve, valves, "dy-valve", n + 1, pos)
                    else:
                        valve.location = pos
                    n += 1
    s = skin()
    for i in range(3):
        x = -47.898 + i * 7.543
        sb_steps(s, (x, -30.664, 0.232), (x, -25.475, 3.742), 1.271, 20)
        sb_walk(s, x, -23.449, 3.822, 1.487, 4.079, "lr")
        for d in (-1, 1):
            sx = x + 1.868 * d
            for z in (1.847, 4.849):
                for j in range(4):
                    y = -17.708 + j * 7.884
                    rod(s, "yard-band", (sx, y + 3.709, z), (sx, y + 4.19, z), 0.268, 18)
                pipe(
                    s,
                    "sb-shoe",
                    [
                        (sx, -21.369, z),
                        (sx, -(22.507 if z < 2 else 24.148), z),
                        (sx, -(22.507 if z < 2 else 24.148), 0.274),
                    ],
                    0.271,
                    18,
                )
                pipe(
                    s,
                    "sb-shoe",
                    [
                        (sx, 17.435, z),
                        (sx, 18.948 if z < 2 else 20.369, z),
                        (sx, 18.948 if z < 2 else 20.369, 0.271),
                    ],
                    0.271,
                    18,
                )
        sb_ladder(s, x, 17.721, 0.202, 7.44, 0.612, True)
        sb_walk(s, x, 17.696, 7.594, 5.746, 0.93, "rb")
        sb_guard(s, (x - 2.891, -21.275, 7.594), (x + 2.891, -21.275, 7.594))
    finish(s, "dy-rack-bends", root)


def dy_shield(parent):
    s = skin()
    box(s, "sb-concrete", (0, 0, 0.437), (4.984, 1.784, 0.874), bevel=0.055)
    for k in (-1, 1):
        x = k * 1.247
        for j in range(3):
            z = 1.882 + j * 2.099
            box(s, "yard-mask" if j % 2 else "yard-iron", (x, 0, z), (2.481, 0.517, 2.083), bevel=0.032)
            for y in (-0.297, 0.297):
                box(s, "sb-shadow", (x, y, z + 1.017), (2.48, 0.106, 0.11))
            for d in (-1, 1):
                for t in (-1, 1):
                    for ang in (0, pi):
                        bolt(s, "sb-shoe", ang, 0.241, z + t * 0.779, 0.046, 0.063, x + d * 1.045, 6)
        box(s, "sb-primer", (x - 1.191, 0, 4.08), (0.159, 0.788, 6.497))
    box(s, "sb-primer", (0, 0, 7.182), (4.996, 0.695, 0.239))
    return finish(s, "dy-panel-01", parent)


def dy_hut(owner):
    s = skin()
    box(s, "sb-concrete", (0, 0, 0.221), (4.203, 12.604, 0.441), bevel=0.029)
    box(s, "sb-rail", (0, 0, 1.932), (3.201, 11.948, 3.051), bevel=0.088)
    for j in range(24):
        y = (j - 11.5) * 0.479
        for d in (-1, 1):
            box(s, "sb-rail", (d * 1.601, y, 1.934), (0.095, 0.146, 2.93))
        box(s, "sb-cap", (0, y, 3.481), (3.242, 0.194, 0.109))
    for y in (-5.997, 5.997):
        for d in (-1, 1):
            box(s, "sb-flange", (d * 0.741, y, 1.91), (1.431, 0.094, 2.704), bevel=0.022)
            box(s, "yard-seam", (d * 0.741, y * 1.01, 1.91), (1.324, 0.064, 2.642))
            rod(s, "sb-shoe", (d * 0.247, y * 1.017, 1.11), (d * 0.247, y * 1.017, 2.824), 0.038, 10)
    for d in (-1, 1):
        box(s, "sb-cap", (0, d * 5.576, 3.513), (3.373, 0.128, 0.129))
        for j in range(12):
            box(s, "sb-primer", (d * 1.663, 3.617, 2.011 + 0.072 * j), (0.088, 2.776, 0.031))
    return finish(s, "dy-house-01", owner)


def dy_ground(root):
    s = skin()
    box(s, "yard-grit", (0, 0, 0.08), (111.84, 82.63, 0.16), bevel=0.039)
    for k in range(20):
        x = (k - 9.5) * 5.585
        for j in range(6):
            material = "yard-path" if (k * 3 + j * 5) % 13 in (0, 1) else "yard-tan"
            box(s, material, (x, (j - 2.5) * 13.722, 0.1755), (5.559, 13.704, 0.031))
    for i in range(21):
        x = -48.961 + 4.954 * i
        box(s, "yard-cream", (x, 34.677, 0.199), (2.466, 0.211, 0.016))
    for x, y in ((-25.547, 20.721), (48.452, -23.831), (3.041, 16.326), (-22.99, -18.917)):
        drum(s, "sb-concrete", 0.447, 0.189, 1, 12, (x, y, 0), bevel=0.02)
        rod(s, "yard-band", (x, y, 0.976), (x, y, 9.232), (0.119, 0.066), 10)
        for k in (-1, 1):
            sb_line(s, "sb-rail", (x, y, 8.863), (x + 0.996 * k, y, 9.112), 0.069, 0.092)
            box(s, "sb-flange", (x + 0.957 * k, y, 9.095), (0.627, 0.559, 0.193), bevel=0.023)
            box(s, "yard-white", (x + 0.957 * k, y, 8.991), (0.523, 0.448, 0.029))
    finish(s, "dy-platform", root)
    wall = node("dy-shield", root, hideOnInspection=True)
    src = dy_shield(wall)
    for j in range(18):
        pos = (-39.89 + 5 * j, -37.782, dy_bed)
        if j:
            sb_link(src, wall, "dy-panel", j + 1, pos)
        else:
            src.location = pos
    annex = node("dy-huts", root)
    hut = dy_hut(annex)
    for j, (x, y, angle) in enumerate(
        [
            (-6.356, 13.223, pi / 2),
            (-6.356, 18.005, pi / 2),
            (-22.891, 27.316, 0),
            (-28.419, 27.316, 0),
            (16.879, 27.081, pi / 2),
            (30.579, 27.081, pi / 2),
            (44.291, 27.081, pi / 2),
            (50.849, -9.276, 0),
            (50.849, -29.434, 0),
        ]
    ):
        if j:
            sb_link(hut, annex, "dy-house", j + 1, (x, y, dy_bed), angle)
        else:
            hut.location = (x, y, dy_bed)
            hut.rotation_euler.z = angle


def dy_spools(owner):
    # Large white bends between banks, a distinct feature from above.
    for i, (x, station, r, length) in enumerate(
        (
            (-28.639, -34.226, 0.869, 10.117),
            (-25.119, -34.226, 0.869, 10.117),
            (10.344, -33.871, 0.697, 10.291),
            (12.849, -33.871, 0.697, 10.291),
            (-17.992, -30.616, 0.338, 33.104),
            (-20.643, -30.616, 0.338, 33.104),
        )
    ):
        s = skin()
        h = 2.411
        pipe(
            s,
            "yard-white" if i < 4 else "yard-lid",
            [
                (0, 0, 0.063),
                (0, 0, h),
                (0, length * 0.339, h),
                (0, length * 0.77, h),
                (0, length, h),
                (0, length, 0.063),
            ],
            r,
            32,
        )
        for k in (0.246, 0.302, 0.637, 0.705):
            y = k * length
            rod(s, "yard-seam", (0, y - 0.082, h), (0, y + 0.082, h), r + 0.047, 32)
        for k in (0.285, 0.666):
            y = k * length
            tall = h - r + 0.103
            box(s, "sb-concrete", (0, y, tall * 0.5), (2 * r + 0.539, 1.161, tall), bevel=0.072)
            box(s, "sb-flange", (0, y, tall), (r * 2 + 0.398, 1.191, 0.139))
        for v in (0, length):
            box(s, "yard-mask", (0, v, 0.106), (r * 2 + 0.639, 2 * r + 0.639, 0.212), bevel=0.03)
        finish(s, f"dy-sweep-{i + 1:02d}", owner, (x, station, dy_bed))


def deluge_yard(root):
    dy_ground(root)
    dy_banks(root)
    dy_necks(root)
    dy_west_racks(root)
    dy_spools(node("dy-sweeps", root))
