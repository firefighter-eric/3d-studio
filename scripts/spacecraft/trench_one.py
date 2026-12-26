"""Starbase Pad 1 conversion, late 2026.

Reconstruct the open worksite, not a second operational Pad 2. The lip is
4 m above the lowest point, as on the other pad. No upper mount or bunker.
The azimuth is baked into the source. Drawn for exterior shot matching.
"""

finishes.update(
    {
        "ft-pile": ("706763", 0.42, 0.581),
        "ft-toe": ("827269", 0.37, 0.647),
        "ft-cap": ("bac0c2", 0.59, 0.411),
        "ft-galv": ("a1a6ae", 0.62, 0.38),
        "ft-sheet": ("8e959d", 0.55, 0.527),
        "ft-blue": ("344c60", 0.401, 0.48),
        "ft-slope": ("89817d", 0.29, 0.66),
        "ft-weep": ("564b47", 0.343, 0.605),
        "ft-wheel": ("964535", 0.314, 0.68),
        "ft-anchor": ("bb7055", 0.275, 0.642),
        "ft-mark": ("ed6b36", 0.066, 0.714),
        "ft-azur": ("2c8489", 0.53, 0.46),
        "ft-cloth": ("dd512a", 0.042, 0.815),
        "ft-fresh": ("c7bfb2", 0.02, 0.793),
        "ft-form": ("a79887", 0.024, 0.802),
    }
)
FT_AZ = 0.735


def ft_floor(root):
    bed = node("ft-liner", root, grade=4.0, mouthWidth=18.6)
    # Three main pours between the two rising ramps, with expansion seals.
    s = skin()
    box(s, "sb-base", (0, 0, 0.214), (66.6, 18.6, 0.428), bevel=0.049)
    for x in (-11.1, 0, 11.1):
        box(s, "ft-form", (x, 0, 0.548), (11.083, 17.81, 0.277), bevel=0.022)
        box(s, "ft-weep", (x, 0, 0.698), (11.095, 15.027, 0.029))
        for j in range(5):
            for k in range(6):
                box(
                    s,
                    ("ft-sheet", "ft-slope", "ft-galv", "ft-sheet")[(j * 7 + k) % 4],
                    (x + (j - 2) * 2.22, (k - 2.5) * 2.5, 0.745),
                    (2.204, 2.478, 0.074),
                    bevel=0.012,
                )
    finish(s, "ft-pours", bed)
    s = skin()
    sections = [
        (16.65, 0.782),
        (17.47, 0.82),
        (18.42, 0.943),
        (29.41, 3.4),
        (31.21, 3.797),
        (32.18, 3.955),
        (33.3, 4),
    ]
    rows = []
    for x, h in sections:
        rows.append([(x, -8.536, 0.409), (x, 8.536, 0.409), (x, 8.536, h - 0.08), (x, -8.536, h - 0.08)])
    loft(s, "ft-fresh", rows, caps=True, smooth=False)
    for n, ((x, h), (u, v)) in enumerate(zip(sections, sections[1:])):
        pieces = max(1, round((u - x) / 2.2))
        for j in range(pieces):
            a = (j + 0.003) / pieces
            b = (j + 0.997) / pieces
            for k in range(8):
                y = (k - 3.5) * 2.119
                key = ("ft-sheet", "ft-galv", "ft-cap", "ft-galv", "ft-sheet", "ft-galv")[
                    (k + 3 * j + 2 * n) % 6
                ]
                sb_line(
                    s,
                    key,
                    (x + (u - x) * a, y, h + (v - h) * a - 0.039),
                    (x + (u - x) * b, y, h + (v - h) * b - 0.039),
                    2.106,
                    0.081,
                )
            for k in range(9):
                y = (k - 4) * 2.119
                rod(
                    s,
                    "sb-warm",
                    (x + (u - x) * a, y, h + (v - h) * a),
                    (x + (u - x) * b, y, h + (v - h) * b),
                    0.012,
                    7,
                )
            for k in range(19):
                y = (k - 9) * 0.912
                rod(
                    s,
                    "ft-toe",
                    (x + (u - x) * a, y, h + (v - h) * a),
                    (x + (u - x) * b, y, h + (v - h) * b),
                    0.014,
                    6,
                )
    a = finish(s, "ft-north-ramp", bed)
    b = linked(a, bed, "ft-south-ramp")
    b.rotation_euler.z = pi
    # Capped interlocking sheet piles on both sides of the excavation.
    s = skin()
    for j in range(4):
        x = (j - 1.5) * 0.823
        z = 4.05 + 0.03 * sin(j * 8)
        points = [
            (-0.414, 0.144),
            (-0.253, 0.144),
            (-0.137, -0.139),
            (0.138, -0.139),
            (0.251, 0.144),
            (0.415, 0.144),
        ]
        run = [(x + u, v) for u, v in points] + [(x + u, v - 0.044) for u, v in reversed(points)]
        loft(
            s,
            "ft-pile" if j != 1 else "ft-toe",
            [[(u, v, h) for u, v in run] for h in (0.414, z)],
            caps=True,
            smooth=False,
        )
        for y in (-0.19, 0.162):
            rod(s, "sb-shoe", (x, y - 0.027, 3.532), (x, y + 0.054, 3.532), 0.039, 8)
    sb_line(s, "ft-toe", (-1.645, -0.204, 3.59), (1.645, -0.204, 3.59), 0.157, 0.192, True)
    box(s, "ft-toe", (0, 0, 4.093), (3.283, 0.389, 0.079), bevel=0.009)
    sb_bolts(s, (-1.483, 0, 4.129), (1.483, 0, 4.129), 6, 0.028)
    ref = None
    row = node("ft-piles", bed)
    for d in (-1, 1):
        for j in range(20):
            at = ((j - 9.5) * 3.292, d * 9.067, 0)
            if ref is None:
                ref = finish(s, "ft-cap-01", row, at, pi)
            else:
                sb_link(ref, row, "ft-cap", j + (21 if d > 0 else 1), at, pi if d < 0 else 0)


def ft_walls(root):
    s = skin()
    # Return walls and cast tie holes beyond the steel buckets.
    run = [(16.65, 7.03), (20.75, 6.217), (24.82, 5.391), (28.94, 4.579), (33.27, 4.233)]
    for j, ((x, h), (u, b)) in enumerate(zip(run, run[1:])):
        rows = []
        for t, z in ((x + 0.012, h), (u - 0.012, b)):
            rows.append(
                [
                    (t, 7.58, 0.43),
                    (t, 8.821, 0.43),
                    (t, 8.821, z - 0.077),
                    (t, 8.745, z),
                    (t, 7.718, z),
                    (t, 7.582, z - 0.134),
                ]
            )
        loft(s, ("ft-form", "sb-clay", "ft-fresh", "sb-concrete")[j], rows, caps=True, smooth=False)
        for c in range(4):
            y = 7.774 + c * 0.307
            rod(s, "ft-form", (x + 0.071, y, h), (u - 0.054, y, b), 0.014, 7)
        for c in range(6):
            t = (c + 0.5) / 6
            for k in range(3):
                a = x + t * (u - x)
                z = 0.812 + (h + t * (b - h) - 1.071) * (k + 0.751) / 3
                rod(s, "ft-slope", (a, 7.598, z), (a, 7.574, z), 0.039, 8)
                rod(s, "sb-expansion", (a, 7.581, z), (a, 7.569, z), 0.023, 6)
    front = node("ft-sidewalls", root)
    a = finish(s, "ft-cast-01", front)
    for i, (x, y) in enumerate(((-1, 1), (1, -1), (-1, -1))):
        c = linked(a, front, "ft-cast-0" + str(i + 2))
        c.scale = (x, y, 1)
    # Slanted steel wall sections with rear stiffeners; no finished outer
    # concrete blast shield. Height follows the open silhouette of the work.
    s = skin()
    for j in range(8):
        x = (j - 3.5) * 4.142
        top = 11.818 - max(0, abs(x) - 5.402) * 0.413
        box(s, "sb-base", (x, 7.237, 0.99), (4.122, 3.339, 0.531), bevel=0.043)
        for k in range(4):
            xx = x + (k - 1.5) * 1.032
            sb_line(
                s,
                ("ft-sheet", "ft-galv", "sb-shoe", "ft-sheet")[(j + k * 3) % 4],
                (xx, 5.703, 0.817),
                (xx, 6.091, top),
                1.022,
                0.132,
            )
            for u in (-0.391, 0.391):
                sb_line(
                    s, "sb-flange", (xx + u, 5.802, 0.826), (xx + u, 6.211, top - 0.109), 0.113, 0.149, True
                )
        for b in range(7):
            f = (b + 0.5) / 7
            z = 1.32 + f * (top - 1.32)
            y = 5.967 + 0.388 * f
            sb_line(s, "sb-primer", (x - 2.044, y, z), (x + 2.044, y, z), 0.169, 0.207, True)
        sb_line(s, "sb-flange", (x - 2.069, 6.143, top), (x + 2.069, 6.143, top), 0.44, 0.327, True)
        sb_bolts(s, (x - 1.96, 6.14, top + 0.163), (x + 1.96, 6.14, top + 0.163), 10, 0.041)
        if abs(x) < 7:
            continue
        for d in (-1, 1):
            xx = x + d * 1.437
            sb_line(s, "sb-shoe", (xx, 8.443, 1.214), (xx, 6.324, top - 0.493), 0.223, 0.296, True)
            for h in (0.13, 0.36, 0.62, 0.903):
                z = 1.214 + (top - 1.707) * h
                sb_line(s, "sb-shoe", (xx, 8.443 - 2.119 * h, z), (xx, 5.962 + 0.37 * h, z), 0.145, 0.132)
            box(s, "sb-shoe", (xx, 8.457, 1.283), (0.581, 0.792, 0.119), bevel=0.026)
            sb_bolts(s, (xx - 0.216, 8.772, 1.341), (xx + 0.216, 8.772, 1.341), 3)
    a = finish(s, "ft-backed-wall", front)
    b = linked(a, front, "ft-exposed-wall")
    b.rotation_euler.z = pi
    b["hideOnInspection"] = True


def ft_mounts(root):
    legs = node("ft-leg-set", root)
    s = skin()
    # Open mounting surfaces, visible sockets and separate clamping studs.
    for w, d, z, h, key in (
        (2.476, 2.166, 1.349, 0.32, "ft-galv"),
        (1.911, 1.633, 1.606, 0.218, "sb-primer"),
        (1.863, 1.585, 12.496, 0.395, "sb-shoe"),
        (2.115, 1.953, 12.723, 0.174, "ft-galv"),
    ):
        box(s, key, (0, 0, z), (w, d, h), bevel=0.032)
    for d in (-1, 1):
        box(s, "sb-shoe", (d * 0.803, 0, 7.018), (0.151, 1.437, 10.716), bevel=0.023)
        box(s, "sb-primer", (0, d * 0.681, 7.018), (1.501, 0.075, 10.69), bevel=0.018)
        for y in (-0.447, 0.0, 0.447):
            sb_line(s, "ft-sheet", (d * 0.926, y, 1.645), (d * 0.926, y, 12.354), 0.137, 0.139, True)
        for j in range(9):
            h = 1.696 + j * 1.322
            box(s, "ft-galv", (0, d * 0.739, h), (1.742, 0.115, 0.093), bevel=0.009)
            for x in (-0.571, -0.392, 0.392, 0.571):
                rod(s, "sb-cap", (x, d * 0.762, h), (x, d * 0.84, h), 0.031, 6)
        sb_bolts(s, (-0.961, d * 0.932, 1.509), (0.961, d * 0.932, 1.509), 7, 0.076, 0.127)
        for y in (-0.794, 0.794):
            sb_bolts(s, (d * 0.609, y, 12.812), (d * 0.931, y, 12.812), 3, 0.043, 0.179, "sb-warm")
    for z in (2.61, 6.091, 10.465):
        sb_box_joint(s, 0, 0, z, 1.978, 1.634, 0.325)
    # Recessed open annulus of the attachment plate.
    drum(s, "sb-shadow", 0.668, 12.806, 12.828, 56)
    turn(
        s,
        "ft-galv",
        [
            (0.671, 12.803),
            (0.754, 12.803),
            (0.751, 12.902),
            (0.736, 12.922),
            (0.678, 12.922),
            (0.671, 12.906),
            (0.671, 12.803),
        ],
        56,
    )
    for j in range(28):
        x, y, z = radial(j * tau / 28, 0.561, 12.824)
        drum(s, "ft-toe", 0.053, z, z + 0.104, 12, (x, y, 0))
        drum(s, "sb-zinc", 0.041, z + 0.097, z + 0.24, 10, (x, y, 0))
        drum(s, "ft-cap", 0.067, z + 0.231, z + 0.316, 6, (x, y, 0), bevel=0.005)
    src = None
    for i, (x, y) in enumerate(((-5.25, -7.397), (5.25, -7.397), (5.25, 7.397), (-5.25, 7.397))):
        if not src:
            src = finish(s, "ft-leg-01", legs, (x, y, 0))
        else:
            sb_link(src, legs, "ft-leg", i + 1, (x, y, 0), pi if y > 0 else 0)
    s = skin()
    for d in (-1, 1):
        for j in range(4):
            x = (j - 1.5) * 2.065
            sb_line(
                s,
                "sb-flange",
                (x - 1.044, 6.484 * d, 11.449),
                (x + 1.044, 6.484 * d, 11.449),
                0.334,
                0.46,
                True,
            )
            sb_walk(s, x, d * 7.418, 11.784, 2.045, 1.996, "b" if d > 0 else "f")
            for u in (-0.804, 0.804):
                sb_line(
                    s, "sb-primer", (x + u, d * 6.351, 9.42), (x + u, d * 8.244, 11.567), 0.135, 0.156, True
                )
        sb_line(s, "sb-primer", (-4.401, 8.228 * d, 11.477), (4.401, 8.228 * d, 11.477), 0.255, 0.403, True)
        sb_ladder(s, -0.963, d * 8.495, 1.266, 10.52, 0.572, False)
    finish(s, "ft-catwalks", root)


def ft_spine(root):
    s = skin()
    for y in (-4.833, -2.416, 0, 2.416, 4.833):
        for d in (-1, 1):
            x = d * 6.34
            sb_line(s, "sb-primer", (x, y, 0.902), (d * 0.163, y, 9.229), 0.364, 0.461, True)
            sb_line(s, "sb-flange", (d * 0.844, y, 0.884), (d * 0.16, y, 9.223), 0.321, 0.335, True)
            for j in range(4):
                v = (j + 0.322) / 4
                a = d * (6.34 - 6.177 * v)
                z = 0.902 + 8.327 * v
                sb_line(s, "ft-toe", (a, y, z), (d * (0.844 - v * 0.684), y, z), 0.173, 0.181, True)
                sb_line(
                    s,
                    "ft-toe",
                    (d * (0.844 - v * 0.684), y, z),
                    (a - d * 0.992, y, z + 1.361),
                    0.153,
                    0.168,
                    True,
                )
            box(s, "sb-shoe", (x, y, 0.906), (1.246, 0.998, 0.248), bevel=0.021)
            for u in (-1, 1):
                sb_bolts(
                    s, (x - 0.484, y + u * 0.362, 1.03), (x + 0.484, y + u * 0.362, 1.03), 4, 0.061, 0.133
                )
        box(s, "ft-anchor", (0, y, 9.059), (1.795, 0.082, 0.686), bevel=0.028)
        for x in (-1.022, 1.022):
            for z in (8.817, 9.131):
                rod(s, "sb-zinc", (x, y - 0.299, z), (x, y + 0.299, z), 0.071, 10)
    sb_line(s, "ft-toe", (0, -5.549, 9.392), (0, 5.549, 9.392), 1.899, 0.645, True)
    for d in (-1, 1):
        for x, h in ((1.57, 7.588), (3.449, 4.935), (5.325, 2.533), (7.12, 1.479)):
            sb_line(s, "sb-shoe", (x * d, -5.537, h), (x * d, 5.537, h), 0.313, 0.307, True)
    finish(s, "ft-a-frames", root)

    # A separate centre section stays in place when inspecting the frames.
    run = [
        (0, 10.236),
        (0.331, 10.214),
        (0.561, 10.162),
        (0.758, 10.071),
        (1.141, 9.791),
        (1.661, 9.327),
        (2.015, 8.918),
    ]
    arc = [(-x, z) for x, z in reversed(run[1:])] + run
    s = skin()
    for j in range(20):
        y = (j - 9.5) * 0.55
        rows = [
            [(x, y - 0.272, z - 0.338), (x, y + 0.272, z - 0.338), (x, y + 0.272, z), (x, y - 0.272, z)]
            for x, z in arc
        ]
        loft(s, "ft-cap" if j % 3 else "ft-galv", rows, caps=True, smooth=False)
        for d in (-1, 1):
            tube(s, "sb-shoe", [(x, y + 0.231 * d, z + 0.003) for x, z in arc], 0.014, 7)
            for x, z in arc[1:-1]:
                drum(s, "sb-primer", 0.038, z - 0.018, z + 0.019, 10, (x, y + d * 0.104, 0))
                drum(s, "ft-weep", 0.024, z + 0.018, z + 0.021, 10, (x, y + d * 0.104, 0))
    finish(s, "ft-crown", root)

    shells = node("ft-shoulders", root, hideOnInspection=True)
    run = [
        run[-1],
        (2.75, 7.946),
        (3.561, 6.703),
        (4.419, 5.648),
        (5.783, 4.313),
        (6.906, 3.535),
        (8.176, 2.849),
        (9.78, 2.151),
        (11.539, 1.571),
        (13.702, 1.1),
        (15.39, 0.902),
        (16.643, 0.826),
    ]
    for index in range(2):
        s = skin()
        for j, (a, b) in enumerate(zip(run, run[1:])):
            x, z = a
            u, h = b
            n = Vector((z - h, 0, u - x)).normalized()
            row = [
                [
                    (xx, -0.272, v - 0.171),
                    (xx, 0.272, v - 0.171),
                    (xx, 0.272, v - 0.014),
                    (xx, 0.254, v),
                    (xx, -0.254, v),
                    (xx, -0.272, v - 0.014),
                ]
                for xx, v in (a, b)
            ]
            loft(
                s,
                ("ft-sheet", "ft-galv", "ft-galv", "ft-cap")[(j + index * 2) % 4],
                row,
                caps=True,
                smooth=False,
            )
            for d in (-1, 1):
                y = d * 0.128
                for t in (0.12, 0.37, 0.62, 0.87):
                    p = Vector((x + (u - x) * t, y, z + (h - z) * t))
                    rod(s, "ft-cap", p - 0.016 * n, p + 0.023 * n, 0.031, 12)
                    rod(s, "sb-primer", p + 0.021 * n, p + 0.026 * n, 0.021, 9)
                    rod(s, "ft-weep", p + 0.025 * n, p + 0.027 * n, 0.014, 8)
                sb_line(s, "sb-primer", (x, d * 0.228, z - 0.112), (u, d * 0.228, h - 0.112), 0.046, 0.244)
            sb_line(s, "sb-warm", (x, -0.257, z), (u, -0.257, h), 0.016, 0.015)
        ref = None
        for d in (-1, 1):
            for k in range(10):
                j = k * 2 + index
                pos = (0, (j - 9.5) * 0.55, 0)
                if ref is None:
                    ref = finish(s, "ft-strip-" + str(j + 1), shells, pos, pi)
                else:
                    sb_link(ref, shells, "ft-run", j + 1 + (20 if d > 0 else 0), pos, 0 if d > 0 else pi)


def ft_line(root):
    # Water main arriving on the tower side. Segment seams, cradles and
    # termination cap remain visible through the gap beside the lower wall.
    runs = node("ft-feed", root)
    s = skin()
    rod(s, "ft-azur", (-4.241, 0, 0), (4.241, 0, 0), 0.504, 44)
    for d in (-1, 1):
        for x, r, depth, k in (
            (1.93, 0.527, 0.098, "sb-rail"),
            (3.973, 0.518, 0.127, "ft-sheet"),
            (4.185, 0.633, 0.118, "ft-blue"),
            (4.25, 0.612, 0.018, "sb-rail"),
        ):
            rod(s, k, (d * (x - depth / 2), 0, 0), (d * (x + depth / 2), 0, 0), r, 40)
        for j in range(24):
            y, z = 0.574 * sin(tau * j / 24), 0.574 * cos(tau * j / 24)
            rod(s, "sb-cap", (d * 4.055, y, z), (d * 4.183, y, z), 0.034, 6)
        p = d * 1.94
        box(s, "ft-fresh", (p, 0, -0.782), (0.819, 1.261, 0.568), bevel=0.046)
        box(s, "ft-toe", (p, 0, -0.511), (0.55, 1.33, 0.105), bevel=0.012)
        for u in (-1, 1):
            sb_bolts(s, (p - 0.181, u * 0.559, -0.459), (p + 0.181, u * 0.559, -0.459), 3, 0.036, 0.071)
    src = finish(s, "ft-supply-01", runs, (-21.772, -9.914, 5.061))
    for j in range(1, 3):
        sb_link(src, runs, "ft-supply", j + 1, (-21.772 + j * 8.518, -9.914, 5.061))
    s = skin()
    for x in (-26.112, -0.4):
        rod(s, "sb-flange", (x - 0.103, -9.914, 5.061), (x + 0.103, -9.914, 5.061), 0.632, 40)
        for j in range(24):
            y, z = 0.574 * sin(tau * j / 24) - 9.914, 0.574 * cos(tau * j / 24) + 5.061
            rod(s, "ft-sheet", (x - 0.141, y, z), (x + 0.141, y, z), 0.037, 6)
    for x in (-17.513, -8.995):
        rod(s, "ft-blue", (x, -9.921, 5.33), (x, -9.921, 5.849), 0.187, 21)
        drum(s, "ft-anchor", 0.273, 5.785, 5.991, 26, (x, -9.921, 0), 0.022)
        rod(s, "sb-shoe", (x, -9.921, 5.959), (x, -9.921, 6.259), 0.037)
        ring(s, "ft-wheel", 0.35, 6.244, 0.036, 26, 7, (x, -9.921, 0))
        for j in range(6):
            a = tau * j / 6
            rod(
                s, "ft-wheel", (x, -9.921, 6.244), (x + 0.351 * sin(a), -9.921 + 0.351 * cos(a), 6.244), 0.021
            )
    box(s, "sb-concrete", (-13.256, -9.912, 3.91), (26.504, 1.444, 0.18), bevel=0.044)
    finish(s, "ft-vents", runs)


def ft_perimeter(root):
    # Temporary walkways, screens, stakes, and loose stock on timber blocks.
    s = skin()
    for i in range(2):
        x = (i - 0.5) * 1.276
        sb_line(s, "ft-toe", (x, 0, 0.041), (x, 0, 1.211), 0.069, 0.058)
        box(s, "ft-mark", (x, 0, 1.182), (0.094, 0.091, 0.137), bevel=0.009)
        box(s, "ft-slope", (x, 0, 0.062), (0.311, 0.342, 0.126), bevel=0.014)
        for j in range(9):
            y = (j - 4) * 0.027
            sb_line(s, "ft-form", (x - 0.132, y, 0.128), (x + 0.132, y, 0.128), 0.008, 0.005)
    for j in range(31):
        x = (j - 15) * 0.08
        rod(s, "ft-cloth", (x, 0, 0.191), (x, 0, 1.164), 0.0064, 5)
    for j in range(10):
        h = 0.212 + j * 0.101
        rod(s, "ft-mark", (-1.257, -0.009, h), (1.257, -0.009, h), 0.008, 5)
    for h in (0.185, 1.141):
        rod(s, "ft-cloth", (-1.268, 0, h), (1.268, 0, h), 0.022, 8)
    ref = None
    screens = node("ft-screens", root)
    i = 0
    for j in range(26):
        for d in (-1, 1):
            if (d < 0 and j < 13) or (d > 0 and 10 <= j < 16) or j in (5, 19):
                continue
            at = ((j - 12.5) * 2.531, d * 9.031, 4.131)
            i += 1
            if not ref:
                ref = finish(s, "ft-net-01", screens, at)
            else:
                sb_link(ref, screens, "ft-net", i, at)
    rack = node("ft-stock", root)
    s = skin()
    for d in (-1, 1):
        for j in range(3):
            box(s, "sb-rust", (d * (1.171 + 2.147 * j), 0, 0.115), (0.223, 2.068, 0.23), bevel=0.02)
    for j in range(3):
        for k in range(9):
            y = (k - 4) * 0.212
            z = j * 0.181 + 0.322
            a = (k + j * 5) % 7
            lo = -6.356 + 0.033 * a
            hi = 6.396 - 0.041 * a
            turn_mat = ("ft-toe", "sb-rust", "ft-pile", "ft-slope")[a % 4]
            rod(s, turn_mat, (lo, y, z), (hi, y, z), 0.09, 12)
            for d in (-1, 1):
                x = hi if d > 0 else lo
                rod(s, "ft-weep", (x - d * 0.003, y, z), (x + d * 0.006, y, z), 0.075, 12)
    for x in (-5.415, 0, 5.415):
        box(s, "sb-yellow", (x, 0, 0.505), (0.077, 1.929, 0.568), bevel=0.021)
    src = finish(s, "ft-stock-01", rack, (-23.703, 10.743, 4))
    sb_link(src, rack, "ft-stock", 2, (-23.702, 13.101, 4), 0.006)
    s = skin()
    for d in (-1, 1):
        sb_walk(s, d * 10.59, 9.826, 6.769, 6.712, 1.499, "brl")
        for j in range(5):
            x = d * (7.418 + 1.578 * j)
            for y in (9.297, 10.327):
                box(s, "ft-form", (x, y, 4.109), (0.46, 0.448, 0.219), bevel=0.018)
                sb_line(s, "sb-flange", (x, y, 4.163), (x, y, 6.65), 0.146, 0.159, True)
                if j < 4:
                    sb_line(s, "sb-warm", (x, y, 4.273), (x + d * 1.578, y, 6.582), 0.059, 0.061)
                    sb_line(s, "ft-galv", (x, y, 6.582), (x + d * 1.578, y, 4.273), 0.059, 0.061)
            sb_line(s, "sb-flange", (x, 9.032, 6.552), (x, 10.576, 6.552), 0.119, 0.134, True)
    finish(s, "ft-scaffold", root)


def trench_one(root):
    work = node("ft-grade", root, az=FT_AZ)
    ft_floor(work)
    ft_walls(work)
    ft_mounts(work)
    ft_spine(work)
    ft_line(work)
    ft_perimeter(work)
