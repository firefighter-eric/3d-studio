"""Flat Starlink simulators seen in the Flight 10 deployment video, August 2025.

The long dimension lies along X, the five rows along Y. Model one article,
pivot it upright once built and keep the in-bay viewing arrangement in the UI.
"""

finishes.update(
    {
        "shot-peened": ("adb2be", 0.68, 0.401),
        "satin-channel": ("d2cebf", 0.67, 0.342),
        "milled-bevel": ("e2e3e6", 0.789, 0.27),
        "slot-wall": ("777d88", 0.69, 0.413),
        "spring-steel": ("56575f", 0.67, 0.316),
        "keeper": ("d8bd83", 0.687, 0.363),
    }
)


def slotted_strip(parent):
    # One shared column. Each long opening joins the two outer faces through
    # its own rounded throat. Light passes through both faces and the web.
    s = skin()
    hw = 0.078
    bounds = (-1.42, -0.979, -0.403, 0.403, 0.979, 1.42)
    for k in range(5):
        low, high = bounds[k : k + 2]
        y = (low + high) / 2
        end = (high - low) / 2 - (0.165 if k == 2 else 0.118)
        a_seq = circle(0, pi, 20)

        def throat(r, z):
            return [(u * r * cos(a), y + u * (end + r * sin(a)), z) for u in (1, -1) for a in a_seq]

        def rim(z):
            return [(u * hw * cos(a), y + u * (high - low) / 2, z) for u in (1, -1) for a in a_seq]

        loft(s, "shot-peened", [rim(0.047), throat(0.033, 0.047)], smooth=False)
        loft(s, "milled-bevel", [throat(0.033, 0.047), throat(0.029, 0.0458), throat(0.026, 0.042)])
        loft(s, "slot-wall", [throat(0.026, 0.042), throat(0.026, -0.042)])
        loft(s, "milled-bevel", [throat(0.026, -0.042), throat(0.029, -0.0458), throat(0.033, -0.047)])
        loft(s, "satin-channel", [throat(0.033, -0.047), rim(-0.047)], smooth=False)
    return finish(s, "slot-column", parent, at=(0.133, 0, 0), apertureCount=5)


def simulator_module(parent):
    panel = node("slotted-half", parent, slotColumns=16)
    master = slotted_strip(panel)
    for j in range(1, 16):
        linked(master, panel, "slot-column").location.x += 0.156 * j
    s = skin()
    for x in (0.055, 2.551):
        box(s, "slot-wall", (x, 0, 0), (0.009, 2.84, 0.092), bevel=0.0016)
    for end in (-1, 1):
        # Bright rolled edge with a darker longitudinal recess.
        for offset, width, thickness, colour in (
            (1.477, 0.116, 0.103, "aluminium-face"),
            (1.558, 0.054, 0.09, "titanium"),
            (1.585, 0.05, 0.118, "polished-face"),
        ):
            box(s, colour, (1.303, end * offset, 0), (2.502, width, thickness), bevel=0.005)
        for dx in (-1, 1):
            box(s, "satin-channel", (1.303, 1.494 * end, dx * 0.053), (2.485, 0.042, 0.017), bevel=0.0024)
        for j in range(16):
            x = 0.133 + j * 0.156
            for z in (-0.052, 0.052):
                drum(s, "spring-steel", 0.0103, z - 0.0018, z + 0.0018, 12, (x, 1.45 * end, 0))
        for j in range(2):
            y = end * (0.408 + 0.571 * j)
            box(s, "satin-channel", (1.303, y, -0.058), (2.518, 0.063, 0.025), bevel=0.0037)
            box(s, "titanium", (1.303, y, -0.071), (2.472, 0.035, 0.004), bevel=0.001)
            if not j:
                box(s, "magnesium", (1.303, y, 0.051), (2.498, 0.064, 0.01), bevel=0.0013)
                box(s, "polished-face", (1.303, y + 0.016, 0.057), (2.49, 0.017, 0.007), bevel=0.0013)
    finish(s, "crossmembers", panel)
    return panel


def end_channel(panel):
    s = skin()
    # Pair of return lips and centered web are visible edge-on through the slot.
    box(s, "spring-steel", (2.567, 0, 0), (0.034, 3.196, 0.138), bevel=0.004)
    for face_sign in (-1, 1):
        box(s, "magnesium", (2.547, 0, 0.065 * face_sign), (0.106, 3.208, 0.022), bevel=0.004)
        box(s, "milled-bevel", (2.581, 0, 0.073 * face_sign), (0.027, 3.201, 0.013), bevel=0.003)
    for end in (-1, 1):
        box(s, "satin-channel", (2.574, end * 1.46, 0), (0.051, 0.198, 0.121), bevel=0.007)
        box(s, "slot-wall", (2.595, end * 1.457, 0), (0.01, 0.114, 0.052), bevel=0.004)
        for j in range(6):
            y = end * (0.143 + 0.211 * j)
            bolt(s, "steel", pi / 2, 2.582, 0, 0.016, 0.009, y, 12)
            for a in (-1, 1):
                drum(s, "spring-steel", 0.0094, 0.075, 0.078, 10, (2.528, y + a * 0.042, 0))
    finish(s, "outer-channel", panel)


def simulator_join(parent):
    s = skin()
    # Vertical line through the released object. Omit the two dispenser
    # tracks that remain in the payload bay as each article slides away.
    box(s, "spring-steel", (0, 0, 0), (0.113, 3.207, 0.106), bevel=0.0052)
    for u in (-1, 1):
        box(s, "magnesium", (u * 0.046, 0, 0), (0.031, 3.217, 0.134), bevel=0.003)
        for face_sign in (-1, 1):
            box(s, "brushed-aluminium", (u * 0.041, 0, 0.062 * face_sign), (0.044, 3.176, 0.012), bevel=0.002)
    for j in range(15):
        y = (j - 7) * 0.209
        outer = abs(j - 7) >= 6
        for side in (-1, 1):
            z = side * 0.060
            box(s, "steel" if not outer else "titanium", (0, y, z), (0.139, 0.089, 0.025), bevel=0.0053)
            for u in (-1, 1):
                pos = (0.048 * u, y, 0)
                lo = 0.072 if side > 0 else -0.081
                drum(s, "spring-steel", 0.0124, lo, lo + 0.009, 12, pos, bevel=0.0015)
                a = 0.08 if side > 0 else -0.085
                drum(s, "milled-bevel", 0.0087, a, a + 0.005, 6, pos, bevel=0.001)
        if not outer:
            box(s, "keeper", (0, y, 0.072), (0.038, 0.033, 0.006), bevel=0.002)
    # Offset cover strips stop short of the channel. The four visible
    # half-width patches are estimated through the obstruction of the rails.
    for sign in (-1, 1):
        for outboard in (False, True):
            x = sign * (1.925 if outboard else 0.678)
            y = -sign * 1.363
            width = 1.132 if outboard else 1.178
            clipped_pad(s, "slot-wall", x, y, 0.046, width, 0.171, 0.009, 0.014)
            clipped_pad(s, "magnesium", x, y, 0.054, width - 0.017, 0.153, 0.006, 0.014)
            for a in range(-3, 4):
                for b in (-1, 1):
                    pos = (x + a * 0.166, y + b * 0.054, 0)
                    drum(s, "titanium", 0.009, 0.059, 0.062, 14, pos)
                    drum(s, "rim", 0.0067, 0.061, 0.063, 6, pos)
    finish(s, "mating-spine", parent)


def mass_simulator(root):
    unit = node("mass-article", root, (0, 0, 1.61))
    unit.rotation_euler.x = pi / 2
    panel = simulator_module(unit)
    end_channel(panel)
    mirrored = linked(panel, unit, "opposite-half")
    mirrored.rotation_euler.z = pi
    simulator_join(unit)
