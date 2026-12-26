"""Ship 26 in October 2023. The local zero is the bare skirt, not the stand."""

finishes.update(
    {
        "s26-rolled-steel": ("c7c8c8", 0.877, 0.246),
        "s26-satin-steel": ("c6c3bf", 0.871, 0.278),
        "s26-cold-steel": ("bcbfc4", 0.86, 0.294),
        "s26-warm": ("beb6ae", 0.852, 0.338),
        "s26-haze": ("c3bfbd", 0.828, 0.31),
        "s26-rollmark": ("d6d0c2", 0.785, 0.368),
        "s26-heat": ("8b7867", 0.729, 0.427),
        "s26-tack": ("78726d", 0.675, 0.461),
        "s26-clean": ("e0ddcf", 0.828, 0.254),
        "s26-raceway": ("aeafb1", 0.826, 0.231),
        "s26-bronze": ("89705f", 0.74, 0.305),
        "s26-seat": ("4e4948", 0.758, 0.391),
        "s26-graphite": ("393b40", 0.624, 0.392),
        "s26-weld": ("afaca6", 0.793, 0.359),
        "s26-white": ("e2dfd7", 0.196, 0.48),
        "s26-frost": ("e7ecef", 0.069, 0.731),
        "s26-haze-ice": ("c4cbd0", 0.229, 0.683),
    }
)
SHIP26_BELT = 36.21
SHIP26_PITCH = SHIP26_BELT / 20
S26_SERVICE = 0.286
S26_RACE = 0.013


def s26_repeat(parent, label, s, count, offset=0):
    group = node(label, parent)
    part = finish(s, label + "-1", group, az=offset)
    for j in range(1, count):
        linked(part, group, label + "-" + str(j + 1)).rotation_euler.z = offset + j * tau / count


def s26_welds(parent):
    # Aft sheet overlaps, two long belts of attachment marks and the
    # scattered, coarser paired spots by the forward tank. Link sectors.
    s = skin()
    for h in (1.815, 3.632, 5.402):
        for d in (-1, 1):
            for k in range(4):
                bolt(s, "s26-heat", 0, 4.493, h + d * 0.044, 0.014, 0.018, (k - 1.5) * 0.059)
    for d in (-1, 1):
        for z0, length, dz in (
            (0.169, 46, 0.073),
            (5.992, 13, 0.079),
            (27.315, 25, 0.073),
            (30.747, 59, 0.082),
        ):
            for i in range(length):
                bolt(s, "s26-tack" if i % 4 else "s26-weld", 0, 4.494, z0 + i * dz, 0.011, 0.013, 0.083 * d)
        for z in (4.582, 5.078, 25.19, 27.014, 29.427, 33.036):
            bolt(s, "s26-heat", 0, 4.491, z, 0.019, 0.019, 0.039 * d, n=8)
    for i in range(10):
        h = 6.035 + 0.117 * i
        bolt(s, "s26-tack", 0, 4.491, h, 0.021, 0.018, n=9)
    s26_repeat(parent, "s26-spot-welds", s, 96, 0.022)
    # Break the upper straps around the dark opening in the fifteenth roll.
    upper = node("s26-upper-spots", parent)
    s = skin()
    for d in (-1, 1):
        for i in range(16):
            bolt(s, "s26-tack", 0, 4.494, 25.58 + 0.068 * i, 0.011, 0.013, 0.083 * d)
    part = finish(s, "s26-tacks-1", upper, az=0.022)
    for k in range(1, 96):
        if k < 8 or k > 12:
            linked(part, upper, "s26-tacks-" + str(k + 1)).rotation_euler.z = 0.022 + k * tau / 96
    s = skin()
    for h in (4.966, 5.093, 28.551, 34.694, 34.869):
        for d in (-1, 1):
            bolt(s, "s26-seat", 0, 4.487, h, 0.027, 0.024, 0.081 * d, 9)
    s26_repeat(parent, "s26-clips", s, 24, 0.074)


def s26_sheet_normals(stock, s):
    # Very slight undulations in the reflected stripe on the rolled steel.
    # Evaluate both sides of each cutout at the same coordinates so there's
    # no shading seam. Keep the rolled returns and inner wall independent.
    normals = [(0, 0, 0)] * len(s["v"])
    for first, end, direction in s["cylinder"]:
        for i in range(first, end):
            x, y, z = s["v"][i]
            r = sqrt(x * x + y * y)
            u, v = x / r, y / r
            if direction < 0:
                normals[i] = (-u, -v, 0)
                continue
            along = 0.005 * sin(11 * x + 6 * y + 0.427 * z) + 0.002 * sin(19 * y - 0.285 * z)
            vertical = 0.004 * cos(7 * y - 3 * x + 1.303 * z) + 0.002 * cos(4 * x + 5 * y - 0.6 * z)
            normals[i] = (u - along * v, v + along * u, vertical)
    stock.data.normals_split_custom_set_from_vertices(normals)


def s26_hull(parent):
    # These mouths go through the curved sheet and have rolled returns.
    # The backing cups represent what is visible inside each opening.
    ports = {
        11: [(-0.445, 20.775, 0.363, 0.306, False)],
        13: [(-0.169, 23.937, 0.111, 0.115, False), (0.809, 23.89, 0.109, 0.119, False)],
        14: [(0.691, 26.431, 0.538, 0.572, False)],
    }
    family = ("s26-rolled-steel", "tt14-finish", "s26-satin-steel", "tt14-bright")
    s = skin()
    for i in range(20):
        z = SHIP26_PITCH * i
        key = family[(i * 7 + i // 5) % 4] if 2 < i < 14 else ("s26-cold-steel" if i % 2 else "tt14-cold")
        pierced_course(s, key, z, z + SHIP26_PITCH, ports.get(i, ()))
    s26_sheet_normals(finish(s, "s26-courses", parent, courses=20), s)
    s = skin()
    for i in range(1, 21):
        z = i * SHIP26_PITCH
        key = "s26-heat" if i in (1, 2, 3, 11, 12, 15) else "s26-weld"
        ring(s, key, 4.494, z, 0.016 if i < 4 else 0.012, 264, 6)
        band(s, "tt14-abraded", 4.502, z + 0.012, 0.009, 272)
        if i < 3 or i == 11:
            for d in (-1, 1):
                band(s, "s26-bronze", 4.502, z + 0.045 * d, 0.016, 296)
        a = 0.993 + (i * 1.732) % 4.249
        band(s, "s26-weld", 4.503, z - 0.905, 0.996 * SHIP26_PITCH, 2, (a - 0.0018, a + 0.0018))
    finish(s, "s26-butt-welds", parent)
    group = node("s26-side-hatches", parent)
    for j, entries in ports.items():
        for k, (a, h, rx, rz, _) in enumerate(entries):
            s = skin()
            # Recessed grey-black closures and an annular row of screws.
            q = rx / 0.538
            bolt(s, "s26-seat", a, 4.262, h, rx * 1.13, 0.141, n=64)
            bolt(s, "carbon-satin" if j != 13 else "s26-weld", a, 4.392, h, rx * 1.035, 0.031, n=72)
            for i in range(32):
                b = i * pi / 16
                offset = (rx + 0.043) * sin(b)
                z = h + (rz + 0.041) * cos(b)
                bolt(s, "s26-clean", a + offset / 4.5, 4.486, z, 0.018 * q, 0.034, n=7)
                if j == 11:
                    for margin in (0.173, 0.291):
                        bolt(
                            s,
                            "s26-heat",
                            a + (0.434 + margin) * sin(b) / 4.5,
                            4.488,
                            h + (0.396 + margin) * cos(b),
                            0.022,
                            0.027,
                        )
            if j == 13:
                for t in circle(0, tau, 16)[:-1]:
                    bolt(s, "s26-tack", a + 0.046 * sin(t), 4.485, h + 0.202 * cos(t), 0.016, 0.027, n=8)
                for side in (-1, 1):
                    for i in range(3):
                        z = h - 0.252 - i * 0.114
                        bolt(s, "s26-heat", a + 0.007 * side, 4.481, z, 0.021, 0.035)
            if j == 11:
                for margin in (0.189, 0.254):
                    # A ground annular track bends with the parent sheet.
                    path = [
                        radial(a + (0.36 + margin) * sin(t) / 4.5, 4.5, h + (0.3 + margin) * cos(t))
                        for t in circle(0, tau, 107)
                    ]
                    tube(s, "s26-rollmark", path, 0.013, 7)
            finish(s, "s26-port-" + str(j) + "-" + str(k), group)
    s26_welds(parent)


def s26_deck_panels(parent):
    # The underside is an approximation. Keep fasteners at the perimeter
    # and split the shield clear of the two different engine footprints.
    s = skin()
    for radius in (4.02, 4.18):
        ring(s, "titanium", radius, 3.009, 0.018, 192, 6)
    finish(s, "s26-deck-bands", parent)
    s = skin()
    for j in range(16):
        a = (j + 0.5) * tau / 96
        drum(s, "steel", 0.022, 2.984, 3.021, 8, radial(a, 4.1, 0))
    rod(s, "titanium", radial(0, 1.928, 3.003), radial(0, 4.287, 3.003), 0.017, 10)
    for side in (-1, 1):
        for j in range(9):
            drum(s, "s26-weld", 0.016, 2.991, 3.015, 7, radial(0, 2.012 + 0.224 * j, 0, 0.065 * side))
    s26_repeat(parent, "s26-shield-joints", s, 6, pi / 6)


def s26_skirt(parent):
    s = skin()
    turn(
        s,
        "engine-alloy",
        [(4.477, 0.18), (4.274, 0.066), (4.24, 0.026), (4.255, 0), (4.487, 0), (4.501, 0.018)],
        228,
    )
    ring(s, "s26-weld", 4.492, 0.021, 0.016, 228)
    drum(s, "engine-alloy", 4.476, 3.006, 3.281, 228, bevel=0.03)
    for z in (0.274, 1.854, 2.927):
        turn(
            s,
            "titanium",
            [(4.481, z + 0.028), (4.328, z + 0.034), (4.32, z - 0.018), (4.48, z - 0.033)],
            214,
            smooth=False,
        )
    finish(s, "s26-engine-deck", parent)
    s = skin()
    for d in (-1, 1):
        plate(s, "engine-alloy", 0, 4.413, 1.51, 0.013, 2.906, 0.143, 0.002, 0.067 * d)
        for i in range(4):
            bolt(s, "titanium", 0, 4.332, 0.542 + i * 0.661, 0.018, 0.026, 0.049 * d)
    plate(s, "titanium", 0, 4.351, 1.52, 0.153, 2.922, 0.026, 0.006)
    drum(s, "s26-seat", 0.027, 0.002, 0.081, 8, (0, -4.407, 0))
    s26_repeat(parent, "s26-skirt-channels", s, 96, 0.031)
    s = skin()
    for k in range(3):
        a = k * tau / 3
        for b, r, w in ((a, 1.09, 0.533), (a + pi / 3, 2.98, 0.694)):
            pt = radial(b, r, 0)
            for phase in (2.891, 2.964):
                ring(s, "titanium", w, phase, 0.051, 52, 8, pt)
            for j in range(16):
                x, y, _ = radial(j * pi / 8, w + 0.085, 0)
                drum(s, "steel", 0.026, 2.912, 3.025, 7, (pt[0] + x, pt[1] + y, 0))
            for d in (-1, 1):
                rod(
                    s, "bell-alloy", radial(b, r, 2.967, 0.656 * d), radial(b, r, 1.954, 0.269 * d), 0.054, 16
                )
    finish(s, "s26-engine-seats", parent)
    s26_deck_panels(parent)
    ship_engines(parent)
