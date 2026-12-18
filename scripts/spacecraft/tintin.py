"""Folding array study for the PAZ demonstration satellites."""

from math import acos

finishes.update(
    {
        "tin-pv": ("344460", 0.341, 0.256),
        "tin-blue": ("415476", 0.383, 0.22),
        "tin-tape": ("9e8a73", 0.446, 0.439),
        "tin-back": ("423c40", 0.147, 0.519),
        "tin-fabric": ("383b42", 0.248, 0.477),
    }
)

TT_FOLDS = 32
TT_EXTENDED = 8
TT_PACK = 0.20
TT_Y = 0.58


def leaf_plate(parent):
    # One 250 mm strip. Pairs of hinges accordion into the 200 mm stack.
    s = skin()
    box(s, "tin-back", (0, 0, 0), (0.0017, 0.247, 2))
    for i in range(22):
        z = (i - 10.5) * 0.0894
        for j in range(3):
            y = (j - 1) * 0.0789
            start = len(s["v"])
            s["v"].extend(
                [
                    (-0.0011, y + u, z + v)
                    for u, v in [
                        (-0.0386, -0.038),
                        (-0.032, -0.044),
                        (0.032, -0.044),
                        (0.0386, -0.037),
                        (0.0386, 0.037),
                        (0.032, 0.044),
                        (-0.032, 0.044),
                        (-0.0386, 0.037),
                    ]
                ]
            )
            face(s, "tin-blue" if (i + j) % 8 == 0 else "tin-pv", list(range(start, start + 8))[::-1])
    for j in (-1, 0, 1):
        for t in (-1, 1):
            y = j * 0.0789 + t * 0.017
            r = len(s["v"])
            s["v"].extend(
                [
                    (-0.00126, y + u, z)
                    for u, z in [(-0.00051, -0.989), (-0.00051, 0.989), (0.00051, 0.989), (0.00051, -0.989)]
                ]
            )
            face(s, "steel", list(range(r, r + 4)))
        box(s, "tin-fabric", (0.00095, 0.08 * j, 0), (0.00035, 0.0774, 1.971))
    for d in (-1, 1):
        box(s, "tin-tape", (-0.0011, 0, 0.99 * d), (0.0006, 0.239, 0.011))
        rod(s, "micron-carbon", (0, 0.1236 * d, -0.997), (0, 0.1236 * d, 0.997), 0.00136, 7)
    return finish(s, "fore-leaf-01", parent, cells=66)


def frame_bar(s, p, q, width, height):
    x, y, z = p
    u, v, w = q
    length = sqrt((w - z) ** 2 + (u - x) ** 2)
    start = len(s["v"])
    box(s, "micron-carbon", ((x + u) / 2, (y + v) / 2, (z + w) / 2), (width, height, length), bevel=0.0018)
    # Orient the bevelled brace in the XZ plane without warping its cross-section.
    for i in range(start, len(s["v"])):
        a, b, c = s["v"][i]
        a -= (x + u) / 2
        c -= (z + w) / 2
        s["v"][i] = (
            (x + u) / 2 + ((w - z) * a + (u - x) * c) / length,
            b,
            (z + w) / 2 + ((w - z) * c - (u - x) * a) / length,
        )


def closed_frame(parent, d, side):
    s = skin()
    # Six openwork X bays over the carbon blanket. Line the two latch stations
    # up with the cross bolts on the strip beside the solar packet.
    for k in range(6):
        z = (k - 2.5) / 3
        box(s, "micron-pitch", (0, 0, z), (0.332, 0.016, 0.3325), bevel=0.005)
        for i in range(26):
            x = (i - 12.5) * 0.012
            box(s, "micron-veins" if i % 3 else "micron-carbon", (x, d * 0.008, z), (0.009, 0.003, 0.307))
        for sign in (-1, 1):
            for axis in (-1, 1):
                box(
                    s,
                    "micron-carbon",
                    (0.078 * sign, d * 0.012, z + 0.075 * axis),
                    (0.089, 0.006, 0.087),
                    bevel=0.0022,
                )
            frame_bar(
                s, (-0.156, d * 0.017, z - 0.157 * sign), (0.156, d * 0.017, z + 0.157 * sign), 0.018, 0.019
            )
            box(s, "micron-pitch", (0, d * 0.021, z + sign * 0.158), (0.351, 0.026, 0.014), bevel=0.003)
            for x in (-0.121, 0.119):
                rod(s, "rivets", (x, d * 0.031, z + sign * 0.158), (x, d * 0.036, z + sign * 0.158), 0.004, 8)
        box(s, "micron-carbon", (0, d * 0.019, z), (0.334, 0.023, 0.012), bevel=0.002)
        box(s, "micron-carbon", (0, d * 0.021, z), (0.014, 0.027, 0.328), bevel=0.002)
        rod(s, "micron-veins", (0, d * 0.024, z), (0, d * 0.036, z), 0.013, 22)
        rod(s, "carbon", (0, d * 0.035, z), (0, d * 0.04, z), 0.008, 12)
    for t in (-1, 1):
        x = t * 0.166
        box(s, "micron-carbon", (x, d * 0.01, 0), (0.02, 0.04, 2.017), bevel=0.005)
        for i in range(16):
            z = (i - 7.5) * 0.128
            rod(s, "micron-veins", (x, d * 0.023, z), (x, d * 0.034, z), 0.0068, 16)
            rod(s, "steel", (x, d * 0.034, z), (x, d * 0.037, z), 0.0037, 6)
        z = t / 3
        box(s, "micron-carbon", (0, d * 0.033, z), (0.338, 0.02, 0.044), bevel=0.004)
        for i in range(3):
            x = (i - 1) * 0.057
            r = 0.013 if i != 1 else 0.022
            rod(s, "steel", (x, d * 0.043, z), (x, d * 0.048, z), r, 6)
            rod(s, "brass", (x, d * 0.048, z), (x, d * 0.052, z), r * 0.81, 12)
            rod(s, "micron-pitch", (x, d * 0.052, z), (x, d * 0.054, z), r * 0.56, 6)
            rod(s, "brushed-aluminium", (x, d * 0.054, z), (x, d * 0.055, z), r * 0.28, 10)
        for i in range(3):
            x = 0.141 * (i - 1)
            drum(s, "micron-veins", 0.009, t * 1.012 - 0.009, t * 1.012 + 0.009, 12, (x, 0, 0))
            drum(s, "steel", 0.004, t * 1.022 - 0.005, t * 1.022 + 0.005, 8, (x, 0, 0))
    for t in (-1, 1):
        box(s, "micron-pitch", (0.214, d * 0.009, t * 0.694), (0.088, 0.029, 0.03), bevel=0.004)
        rod(s, "titanium", (0.211, d * 0.009, t * 0.694), (0.214, d * 0.031, t * 0.694), 0.011, 16)
    box(s, "micron-carbon", (0.245, 0, 0), (0.038, 0.041, 2.036), bevel=0.006)
    for z in (-0.889, -0.401, 0.401, 0.889):
        box(s, "micron-veins", (0.242, d * 0.014, z), (0.067, 0.02, 0.061), bevel=0.007)
        rod(s, "steel", (0.242, d * 0.019, z), (0.242, d * 0.033, z), 0.015, 15)
        rod(s, "brass", (0.242, d * 0.029, z), (0.242, d * 0.035, z), 0.007, 8)
    finish(
        s,
        side + "-end-frame",
        parent,
        (0, d * (TT_Y + TT_PACK + 0.01), TT_AXIS),
        extendedY=d * (TT_Y + TT_EXTENDED + 0.01),
    )


def scissor_pair(root):
    s = skin()
    # Each strut keeps its length in both poses. Two bearings and an
    # offset centre bushing cover the hinge axes rather than stretching the mesh.
    box(s, "micron-carbon", (0, 0, 0), (0.024, 1.656, 0.027), bevel=0.0048)
    box(s, "micron-veins", (0.012, 0, 0), (0.003, 1.613, 0.012))
    for j in (-1, 0, 1):
        y = j * 0.828
        rod(s, "titanium", (-0.02, y, 0), (0.02, y, 0), 0.019, 28)
        rod(s, "steel", (-0.022, y, 0), (0.022, y, 0), 0.012, 23)
        rod(s, "micron-pitch", (-0.023, y, 0), (0.023, y, 0), 0.0067, 10)
    return finish(s, "fore-arm-1", root)


def folding_case(root):
    for d, side in ((-1, "fore"), (1, "aft")):
        group = node(side + "-panel", root)
        closed_frame(group, d, side)
        panels = node(side + "-leaves", group)
        for j in range(TT_FOLDS):
            if d < 0 and j == 0:
                master = leaf_plate(panels)
                part = master
            else:
                part = linked(master, panels, side + "-leaf-" + str(j + 1))
            u = (j + 0.5) / TT_FOLDS
            part.location = (0, d * (TT_Y + u * TT_PACK), TT_AXIS)
            part.rotation_euler.z = d * (1 if j % 2 == 0 else -1) * acos(TT_PACK / TT_EXTENDED)
            part["extendedY"] = d * (TT_Y + u * TT_EXTENDED)
        truss = node(side + "-cross-arms", group)
        for j in range(10):
            if d < 0 and j == 0:
                arm = scissor_pair(truss)
                strut = arm
            else:
                strut = linked(arm, truss, side + "-arm-" + str(j + 1))
            u = (j // 2 + 0.5) / 5
            sign = d * (1 if j % 2 == 0 else -1)
            strut.location = (0.241 + sign * 0.019, d * (TT_Y + u * TT_PACK), TT_AXIS)
            strut.rotation_euler.x = sign * acos(TT_PACK / (5 * 1.656))
            strut["extendedRoll"] = sign * acos(TT_EXTENDED / (5 * 1.656))
            strut["extendedY"] = d * (TT_Y + u * TT_EXTENDED)
        s = skin()
        box(s, "micron-carbon", (-0.155, d * 0.559, TT_AXIS), (0.026, 0.039, 2.033), bevel=0.006)
        for sign in (-1, 1):
            box(
                s,
                "micron-carbon",
                (0.22 + 0.036 * sign, d * 0.556, TT_AXIS),
                (0.027, 0.041, 2.041),
                bevel=0.006,
            )
            z = TT_AXIS + 0.938 * sign
            rod(s, "steel", (0.26, d * 0.526, z), (0.216, d * 0.563, z), 0.006)
            for x in (-0.145, 0.19, 0.241, 0.265):
                z = TT_AXIS + 1.017 * sign
                drum(s, "titanium", 0.009, z - 0.014, z + 0.014, 13, (x, d * 0.557, 0))
                drum(
                    s,
                    "steel",
                    0.006,
                    TT_AXIS + sign * 1.034 - 0.006,
                    TT_AXIS + sign * 1.034 + 0.006,
                    9,
                    (x, d * 0.557, 0),
                )
        for j in range(3):
            z = TT_AXIS + (j - 1) * 0.356
            box(s, "micron-carbon", (0.025, d * 0.548, z), (0.437, 0.051, 0.044), bevel=0.006)
            box(s, "micron-veins", (0.23, d * 0.556, z), (0.094, 0.052, 0.101), bevel=0.008)
            for x in (0.215, 0.244):
                rod(s, "brass", (x, d * 0.568, z), (x, d * 0.583, z), 0.011, 14)
                rod(s, "titanium", (x, d * 0.582, z), (x, d * 0.59, z), 0.006, 8)
        for h in (0.258, 1.832):
            for x in (-0.155, 0.217):
                rod(s, "micron-carbon", (x, d * 0.401, h), (x, d * 0.558, h), 0.016)
                rod(s, "steel", (x, d * 0.408, h), (x, d * 0.443, h), 0.021)
        finish(s, side + "-fixed-frame", group)


def microsat_two(root):
    root["busMetres"] = [0.7, 0.7, 1.1]
    microsat_core(root)
    payload_frame(root)
    microsat_payload(root)
    instrument_racks(root)
    folding_case(root)
