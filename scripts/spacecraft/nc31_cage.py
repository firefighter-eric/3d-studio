"""The shorter two-level cage with outside load arms at Massey's, March 2023."""

NC31_A = 6.455
NC31_B = 13.913


def nc31_frame(rig):
    # The 2022 rebuild retained the lower legs and introduced two taller,
    # open bays. The side frames stand proud of the six main columns.
    s = skin()
    for j, (lo, hi) in enumerate(((-0.412, NC31_A), (NC31_A, NC31_B))):
        p = (0, -NC_R, 0)
        drum(s, "nc-zinc", 0.168, lo, hi, 48, p, 0.011)
        for h in (lo + 0.098, hi - 0.109):
            nc_flange(s, 0, NC_R, h, 0.248, 0.152, "nc-zinc")
        for h in (lo + 0.907, (lo + hi) / 2, hi - 1.085):
            for offset in (-0.019, 0.019):
                ring(s, "nc-worn", 0.167, h + offset, 0.009, 48, 7, p)
            plate(s, "nc-edge", 0, NC_R + 0.171, h, 0.065, 0.122, 0.029, 0.005)
    for h in (NC31_A, NC31_B):
        plate(s, "nc-zinc", 0, NC_R, h, 0.478, 0.239, 0.489, 0.026)
        for d in (-1, 1):
            brace(s, "nc-zinc", (d * 0.163, -NC_R, h - 0.451), (d * 0.471, -NC_R + 0.241, h), 0.093, 0.14)
            for j in range(3):
                bolt(s, "nc-worn", 0, NC_R + 0.237, h + 0.057 * j - 0.061, 0.021, 0.029, d * 0.173)
    plate(s, "nc-zinc", 0, NC_R, -0.346, 0.748, 0.214, 0.816, 0.022)
    for d in (-1, 1):
        plate(s, "nc-zinc", 0, NC_R, -0.196, 0.087, 0.272, 0.524, 0.016, d * 0.173)
        for t in (-1, 1):
            drum(s, "nc-worn", 0.041, -0.264, -0.193, 6, (d * 0.261, -NC_R + 0.302 * t, 0))
    # Lifting eyes mounted above the six white roof corners.
    z = NC31_B + 0.259
    rows = [
        [(r * cos(t), -NC_R + y, z + r * sin(t)) for t in circle(0, tau, 29)[:-1]]
        for r, y in (
            (0.063, 0.063),
            (0.166, 0.063),
            (0.174, 0.044),
            (0.174, -0.044),
            (0.166, -0.063),
            (0.063, -0.063),
            (0.057, -0.053),
            (0.057, 0.053),
            (0.063, 0.063),
        )
    ]
    loft(s, "nc-strap", rows)
    plate(s, "nc-edge", 0, NC_R, z - 0.132, 0.356, 0.149, 0.166, 0.018)
    nc_set(s, rig, "nc31-pillars", 6, pi / 6)
    s = skin()
    for z in (NC31_A, NC31_B):
        plate(s, "nc-zinc" if z > 10 else "nc-edge", 0, NC_SPAN, z, NC_R - 0.139, 0.212, 0.168, 0.017)
        for x in (-2.206, -1.004, 0.965, 2.017):
            plate(s, "nc-worn", 0, NC_SPAN, z, 0.044, 0.222, 0.188, 0.006, x)
            bolt(s, "nc-zinc", 0, NC_SPAN + 0.076, z, 0.031, 0.032, x)
    nc_wires(s, NC31_A, NC31_B)
    nc_set(s, rig, "nc31-high-bays", 6)
    s = skin()
    nc_wires(s, -0.18, NC31_A)
    for d in (-1, 1):
        u = finish(s, "nc31-low-bay-" + str(d), rig, az=d * pi / 3)
        linked(u, rig, "nc31-low-bay-rear-" + str(d)).rotation_euler.z = 2 * d * pi / 3
    nc_roof(rig, NC31_B, 1.446)


def nc31_reaction(rig):
    s = skin()
    z = NC31_A
    reach = 7.132
    for d in (-1, 1):
        X = d * NC_R / 2
        for h in (z - 0.146, z + 0.089):
            brace(s, "nc-edge", (X, -NC_SPAN, h), (d * 0.327, -reach, h), 0.331, 0.053, b=0.005)
        brace(s, "nc-beam", (X, -NC_SPAN, z), (d * 0.327, -reach, z), 0.208, 0.153)
        brace(s, "nc-strap", (d * 2.786, -NC_SPAN, 0.039), (d * 0.481, -6.305, 3.157), 0.158, 0.133)
        brace(s, "nc-beam", (d * 2.831, -NC_SPAN, z - 0.11), (d * 0.481, -6.305, 3.157), 0.141, 0.122)
        brace(s, "nc-beam", (d * 0.442, -6.358, 3.164), (d * 0.426, -6.952, z - 0.069), 0.113, 0.117)
        for x in (0.309, 0.413):
            plate(s, "nc31-eye", 0, 6.427, 3.191, 0.063, 0.289, 0.361, 0.019, x * d)
        for i in range(14):
            t = (i + 0.5) / 14
            x = (1 - t) * X + t * d * 0.327
            r = (1 - t) * NC_SPAN + t * reach
            drum(s, "nc31-ring", 0.023, z + 0.111, z + 0.146, 6, (x, -r, 0))
        for t in (1, -1):
            brace(
                s,
                "nc-edge",
                (d * 0.48 + t * 0.114, -6.354, 3.208),
                (d * 0.68 + t * 0.114, -5.861, 5.739),
                0.097,
                0.317,
            )
            brace(
                s,
                "nc-strap",
                (d * 0.704 + t * 0.114, -5.511, 6.698),
                (d * 0.719 + t * 0.114, -4.47, 8.9),
                0.074,
                0.33,
            )
        p = (d * 0.471, -6.26, 3.187)
        q = (d * 0.721, -4.482, 8.774)
        sleeved(
            s,
            p,
            q,
            0.204,
            (
                ("nc-strap", 0, 0.449, 1),
                ("nc-piston", 0.442, 0.629, 0.633),
                ("nc-beam", 0.623, 0.977, 0.99),
                ("nc-strap", 0.97, 1, 0.892),
            ),
        )
        for t in (0.044, 0.411, 0.664, 0.914):
            rod(s, "nc31-eye", Vector(p).lerp(Vector(q), t), Vector(p).lerp(Vector(q), t + 0.031), 0.241, 27)
        for h, r in ((8.785, 4.448), (5.842, 5.381), (3.413, 6.288)):
            brace(
                s,
                "nc-edge",
                (d * 0.697, -r, h),
                (d * 0.037, -nc31_radius(h) - 0.539, h - 0.038),
                0.112,
                0.174,
            )
            axle(s, 0, r, h, 0.293, 0.083, "nc31-grey", d * 0.692)
        pipe(
            s,
            "nc-cable",
            [
                (d * 0.733, -6.329, 3.411),
                (d * 0.94, -6.084, 3.866),
                (d * 0.874, -5.843, 5.36),
                (d * 1.013, -5.708, 5.814),
                (d * 1.109, -5.509, 6.311),
                (d * 1.761, -5.324, 6.473),
            ],
            0.023,
        )
    plate(s, "nc-edge", 0, reach - 0.246, z, 1.215, 0.23, 0.879, 0.014)
    plate(s, "nc-beam", 0, 6.304, 3.159, 1.236, 0.227, 0.259, 0.019)
    axle(s, 0, 6.374, 3.174, 1.339, 0.112, "nc31-grey")
    for x in (-0.433, 0.433):
        brace(s, "nc-edge", (x, -7.243, z - 0.056), (x, -6.361, 3.165), 0.102, 0.091)
        plate(s, "nc-worn", 0, 7.302, z, 0.194, 0.101, 0.067, 0.011, x)
    nc_set(s, rig, "nc31-load-arms", 2)


def nc31_perimeter(rig):
    # Three dark rectangular outer rails, supported by thin hanging
    # stays at the top and angle brackets at the bottom.
    for i, h in enumerate((0.542, NC31_A, 11.031)):
        s = skin()
        for r, w, d in ((6.445, 7.471, 0.068), (6.587, 7.548, 0.068)):
            plate(s, "nc-beam", 0, r, h, w, 0.175, d, 0.006)
        plate(s, "nc-edge", 0, 6.519, h + 0.08, 7.507, 0.028, 0.212, 0.003)
        for j in range(6):
            x = (j - 2.5) * 1.211
            plate(s, "nc-worn", 0, 6.52, h, 0.029, 0.157, 0.217, 0.003, x)
        if i != 1:
            for j in range(3):
                start = NC31_B - 0.577 if i == 2 else -0.372
                rod(
                    s,
                    "nc-cable",
                    radial(pi / 6, NC_R, start),
                    radial(pi / 6, 7.52, h, -0.392 + 0.392 * j),
                    0.013,
                    8,
                )
        else:
            brace(s, "nc-beam", radial(pi / 6, NC_R, h), radial(pi / 6, 7.522, h), 0.291, 0.191)
        nc_set(s, rig, "nc31-rail-" + str(i), 6)
    s = skin()
    for a in (pi / 6, pi * 0.5, pi * 1.166, pi * 1.5):
        points = []
        for i in range(23):
            t = i / 22
            p = Vector(radial(a, NC_R + 0.091, NC31_A)).lerp(
                Vector(radial(a + pi / 3, NC_R + 0.093, NC31_A)), t
            )
            points.append((p.x, p.y, p.z - 1.942 * t * (1 - t)))
        tube(s, "nc-cable", points, 0.015, 9)
    finish(s, "nc31-messengers", rig)


def nc31_tower(rig):
    # A separate lattice mast on the near side of the test cage. Keep its
    # repeating cells linked, down to the diagonal straps and tab bolts.
    tower = node("nc31-mast", rig, az=1.236)
    s = skin()
    r = 6.626
    pitch = 0.726
    for d in (-1, 1):
        for e in (-1, 1):
            x = d * 0.24
            y = -r + 0.233 * e
            rod(s, "nc31-grey", (x, y, 0), (x, y, pitch), 0.023, 15)
            drum(s, "nc-tack", 0.034, 0, 0.043, 16, (x, y, 0))
            for z in (0.058, 0.668):
                box(s, "nc31-grey", (x, y, z), (0.049, 0.039, 0.109), bevel=0.004)
                bolt(s, "nc-zinc", 0, -y + 0.013, z, 0.014, 0.019, x)
        for z in (0.032, 0.688):
            rod(s, "nc31-grey", (-0.242, -r + d * 0.233, z), (0.242, -r + d * 0.233, z), 0.014, 10)
            rod(s, "nc31-grey", (d * 0.24, -r - 0.233, z), (d * 0.24, -r + 0.233, z), 0.014, 10)
        for e in (-1, 1):
            y = -r + 0.233 * d + 0.008 * e
            brace(s, "nc31-grey", (-0.232 * e, y, 0.063), (0.232 * e, y, 0.658), 0.022, 0.011, b=0.003)
            brace(
                s,
                "nc31-grey",
                (d * 0.238, -r - 0.226 * e, 0.052),
                (d * 0.238, -r + 0.226 * e, 0.663),
                0.011,
                0.017,
                b=0.003,
            )
    spans = node("nc31-mast-bays", tower)
    first = finish(s, "nc31-mast-1", spans)
    for i in range(23):
        part = first if not i else linked(first, spans, "nc31-mast-" + str(i + 1))
        part.location.z = -0.327 + i * pitch
    s = skin()
    for h, length in ((-0.292, 2.087), (0.531, 0.489), (6.44, 0.537), (11.051, 0.409), (13.88, 1.987)):
        for d in (-1, 1):
            brace(s, "nc31-grey", (d * 0.222, -r - 0.312, h), (d * 0.221, -r + length, h), 0.066, 0.099)
            bolt(s, "nc31-eye", 0, r + 0.339, h, 0.016, 0.016, d * 0.221)
            plate(s, "nc-tack", 0, r + 0.239, h, 0.122, 0.154, 0.19, 0.009, d * 0.24)
    for a in (-0.217, 0.207):
        pipe(
            s,
            "nc-cable",
            [
                (a, -r - 0.221, -0.31),
                (a, -r - 0.343, 1.167),
                (a, -r - 0.336, 6.451),
                (a, -r - 0.322, 10.545),
                (a, -r - 0.342, 14.297),
                (a, -r, 15.975),
            ],
            0.012,
        )
    plate(s, "nc-edge", 0, r, 16.36, 0.633, 0.059, 0.631, 0.009)
    drum(s, "nc31-grey", 0.071, 16.334, 16.937, 24, (0, -r, 0))
    drum(s, "nc-strap", 0.081, 16.914, 16.976, 24, (0, -r, 0))
    plate(s, "nc-zinc", 0, r + 0.261, 11.634, 0.351, 0.661, 0.173, 0.011)
    plate(s, "nc31-grey", 0, r + 0.345, 11.632, 0.267, 0.554, 0.017, 0.008)
    for z in (4.188, 6.512, 11.08, 13.867):
        for dx in (-0.16, 0.16):
            bolt(s, "nc31-eye", 0, r + 0.198, z, 0.033, 0.178, dx, n=16)
    finish(s, "nc31-equipment", tower)


def nc31_safety(rig):
    s = skin()
    r = 2.782
    top = NC31_B
    plate(s, "nc-zinc", 0, r, top + 0.095, 2.761, 0.062, 0.124, 0.011)
    for d in (-1, 1):
        rod(s, "nc-edge", (d * 1.094, -r, top + 0.083), (d * 1.094, -r, top + 0.664), 0.03, 16)
        for z in (top + 0.13, top + 0.609):
            drum(s, "nc31-eye", 0.048, z, z + 0.031, 16, (d * 1.094, -r, 0))
    # Short safety lines between the roof posts.
    for x in (-1.094, 1.094):
        pts = []
        for k in range(27):
            t = k / 26
            pts.append((x * (1 - t), -r, top + 0.614 - 0.624 * t * (1 - t)))
        tube(s, "nc-strap", pts, 0.017, 9)
    rod(s, "nc31-grey", (0, -r, top + 0.081), (0, -r, top + 0.704), 0.035, 17)
    plate(s, "nc-edge", 0, r, top, 0.264, 0.277, 0.546, 0.013)
    nc_set(s, rig, "nc31-guard", 6, pi / 6)
    s = skin()
    for side in (-1, 1):
        a = 0.252 * side
        # The short tie is pinned into the inboard crossbar and the
        # sloping reaction beam. Keep the hose loop clear of both pins.
        z = NC31_A
        for dx in (-0.102, 0.102):
            brace(s, "nc31-grey", radial(a, 5.177, z, dx), radial(a, 6.483, z, dx), 0.056, 0.107, a, 0.006)
        for r in (5.211, 6.332):
            plate(s, "nc-strap", a, r, z, 0.298, 0.274, 0.132, 0.013)
            axle(s, a, r, z, 0.327, 0.069, "nc31-eye")
            for dx in (-0.104, 0.104):
                for dh in (-0.096, 0.096):
                    bolt(s, "nc-zinc", a, r + 0.061, z + dh, 0.019, 0.031, dx)
        for dx in (-0.037, 0.037):
            pipe(
                s,
                "nc-cable",
                [
                    radial(a, 5.2, z + 0.122, dx),
                    radial(a, 5.317, z + 0.419, dx),
                    radial(a, 5.547, z + 0.513, dx),
                    radial(a, 6.146, z + 0.322, dx),
                    radial(a, 6.337, z + 0.107, dx),
                ],
                0.016,
                12,
            )
        for r in (5.52, 5.738, 5.941):
            plate(s, "nc31-eye", a, r, z, 0.239, 0.107, 0.069, 0.007)
            for dx in (-0.091, 0.091):
                drum(s, "nc31-ring", 0.023, z + 0.05, z + 0.079, 6, radial(a, r, 0, dx))
    nc_set(s, rig, "nc31-actuator-fittings", 2)


def second_nose_proof(root):
    hull = node("nc31-body", root, at=(0, 0, NC12_DECK))
    rig = node("test-stand", root, at=(0, 0, NC12_DECK))
    nc31_barrel(hull)
    nc31_skin(hull)
    nc31_tabs(hull)
    nc31_cap(hull)
    nc31_crown(hull)
    nc12_pier(rig)
    nc12_sill(rig)
    nc31_frame(rig)
    nc31_reaction(rig)
    nc31_perimeter(rig)
    nc31_tower(rig)
    nc31_safety(rig)
