"""Six-post load cage as seen in the Boca Chica transport and assembly films."""

finishes.update(
    {
        "nc-zinc": ("d4d3c7", 0.313, 0.477),
        "nc-white": ("ebeae4", 0.201, 0.424),
        "nc-beam": ("242528", 0.565, 0.457),
        "nc-edge": ("3c3d40", 0.563, 0.366),
        "nc-strap": ("141619", 0.381, 0.469),
        "nc-tack": ("9d9182", 0.788, 0.442),
        "nc-worn": ("746455", 0.701, 0.557),
        "nc-piston": ("bcb9b2", 0.912, 0.185),
        "nc-cable": ("24292b", 0.642, 0.398),
    }
)
NC_R = 5.808
NC_SPAN = NC_R * cos(pi / 6)


def nc_set(s, parent, label, count, phase=0):
    group = node(label, parent)
    master = finish(s, label + "-1", group, az=phase)
    for j in range(1, count):
        linked(master, group, label + "-" + str(j + 1)).rotation_euler.z = phase + tau * j / count
    return group


def nc_flange(s, a, r, z, outer, bore, key):
    pos = radial(a, r, 0)
    turn(
        s,
        key,
        [
            (bore, z - 0.05),
            (outer - 0.013, z - 0.05),
            (outer, z - 0.043),
            (outer, z + 0.043),
            (outer - 0.013, z + 0.05),
            (bore, z + 0.05),
            (bore, z - 0.05),
        ],
        42,
        pos,
        smooth=False,
    )
    for i in range(10):
        u, rho = tau * (i + 0.5) / 10, outer - 0.046
        at = radial(a, r + rho * cos(u), 0, rho * sin(u))
        drum(s, "nc-worn", 0.024, z - 0.063, z + 0.058, 12, at)
        drum(s, "nc-zinc", 0.019, z + 0.057, z + 0.084, 6, at)


def nc_posts(rig, bays):
    low, mid, top = bays
    s = skin()
    for j, (z0, z1, rad) in enumerate(((-0.37, low, 0.169), (low, mid, 0.174), (mid, top, 0.172))):
        p = (0, -NC_R, 0)
        drum(s, "nc-white", rad, z0, z1, 52, p, 0.012)
        for z in (z0 + 0.065, z1 - 0.069):
            nc_flange(s, 0, NC_R, z, rad + 0.088, rad - 0.021, "nc-zinc")
        for u in (0.244, 0.757):
            h = z0 + (z1 - z0) * u
            ring(s, "tt14-witness", rad, h, 0.006, 46, 6, p)
    plate(s, "nc-white", 0, NC_R, -0.186, 0.781, 0.559, 0.789, 0.017)
    plate(s, "nc-zinc", 0, NC_R, -0.46, 0.814, 0.062, 0.819, 0.006)
    for d in (-1, 1):
        for dx in (-0.303, -0.226, 0.226, 0.303):
            drum(s, "nc-worn", 0.032, 0.074, 0.096, 12, (dx, -NC_R + d * 0.271, 0))
            drum(s, "nc-zinc", 0.024, 0.09, 0.121, 6, (dx, -NC_R + d * 0.271, 0))
    for h in (low, mid, top):
        plate(s, "nc-zinc", 0, NC_R, h, 0.393, 0.216, 0.411, 0.026)
    for h in (low + 0.26, mid - 0.26, mid + 0.26, top - 0.272):
        for i in range(9):
            t = i * tau / 9
            for j in range(2):
                x = 0.166 * sin(t)
                r = NC_R + 0.166 * cos(t)
                d = 0.039 * (-1 if j else 1)
                rod(s, "nc-zinc", (x, -r, h + d), (0.196 * sin(t), -NC_R - 0.196 * cos(t), h + d), 0.017, 10)
        ring(s, "nc-zinc", 0.181, h, 0.014, 42, 7, (0, -NC_R, 0))
    for d in (-1, 1):
        plate(s, "nc-zinc", 0, NC_R + 0.204, low - 0.304, 0.301, 0.587, 0.091, 0.018, d * 0.162)
        for i in range(4):
            for dx in (-0.091, 0.091):
                bolt(s, "nc-tack", 0, NC_R + 0.247, low - 0.488 + 0.121 * i, 0.021, 0.026, d * 0.162 + dx, 6)
    nc_set(s, rig, "nc-columns", 6, pi / 6)
    s = skin()
    for z in (low, top):
        plate(s, "nc-zinc", 0, NC_SPAN, z, NC_R - 0.189, 0.198, 0.153, 0.01)
        for dx in (-1.75, 0, 1.75):
            plate(s, "nc-white", 0, NC_SPAN, z, 0.122, 0.228, 0.176, 0.011, dx)
            for dz in (-0.06, 0.051):
                bolt(s, "seam", 0, NC_SPAN + 0.081, z + dz, 0.014, 0.015, dx)
    nc_set(s, rig, "nc-ties", 6)


def nc_cross(s, z0, z1, foot, reach):
    # Keep the back diagonal clear of the front flange at the X.
    for d in (-1, 1):
        y = NC_SPAN + d * 0.126
        a = radial(0, y, z0 + 0.166, d * (-NC_R * 0.5 + 0.169))
        b = radial(0, y, z1 - 0.166, d * (NC_R * 0.5 - 0.169))
        if foot:
            brace(s, "nc-beam", a, b, 0.311, 0.188, b=0.009)
            for side in (-1, 1):
                delta = Vector((0, side * 0.099, 0))
                brace(s, "nc-edge", Vector(a) + delta, Vector(b) + delta, 0.371, 0.019, b=0.003)
        else:
            axis = Vector(b) - Vector(a)
            for u, v in ((0, 0.415), (0.585, 1)):
                A = Vector(a) + axis * u
                B = Vector(a) + axis * v
                brace(s, "nc-beam", A, B, 0.187, 0.196, b=0.009)
                brace(s, "nc-edge", A, Vector(a) + axis * (u + 0.027), 0.199, 0.21, b=0.009)
            # Loading brackets project well beyond the hexagon.
            brace(
                s, "nc-strap", Vector(a) + axis * 0.405, radial(0, reach, (z0 + z1) / 2), 0.214, 0.18, b=0.01
            )
            brace(
                s, "nc-strap", Vector(a) + axis * 0.594, radial(0, reach, (z0 + z1) / 2), 0.214, 0.18, b=0.01
            )
        for end, sign in ((Vector(a), 1), (Vector(b), -1)):
            x = end.x + d * sign * 0.097
            h = end.z + sign * 0.206
            plate(s, "nc-beam", 0, y, h, 0.301, 0.404, 0.199, 0.037, x)
            plate(
                s,
                "nc-zinc" if foot else "nc-edge",
                0,
                NC_SPAN,
                end.z - sign * 0.017,
                0.314,
                0.271,
                0.458,
                0.034,
                end.x,
            )
            for j in range(2):
                bolt(
                    s,
                    "nc-zinc",
                    0,
                    NC_SPAN - 0.236,
                    h + sign * 0.064 * j,
                    0.038,
                    0.494,
                    x + d * sign * j * 0.034,
                    12,
                )
            for i in range(4):
                bolt(
                    s,
                    "nc-edge",
                    0,
                    NC_SPAN + 0.216,
                    end.z - 0.067 + (i // 2) * 0.125,
                    0.014,
                    0.023,
                    end.x + ((i % 2) - 0.5) * 0.189,
                )
    if foot:
        plate(s, "nc-beam", 0, NC_SPAN, (z0 + z1) * 0.5, 0.272, 0.323, 0.284, 0.012)
        bolt(s, "nc-zinc", 0, NC_SPAN - 0.264, (z0 + z1) * 0.5, 0.056, 0.528, n=16)


def nc_wires(s, z0, z1):
    for sign in (-1, 1):
        y = NC_SPAN + sign * 0.043
        a = radial(0, y, z0 + 0.337, -sign * 2.662)
        b = radial(0, y, z1 - 0.34, sign * 2.662)
        rod(s, "nc-cable", a, b, 0.023, 10)
        for p, q in ((a, b), (b, a)):
            for lo, hi, r, key in (
                (-0.023, 0.006, 0.055, "nc-beam"),
                (0.006, 0.021, 0.047, "nc-edge"),
                (0.022, 0.031, 0.031, "nc-worn"),
                (0.032, 0.037, 0.041, "titanium"),
            ):
                rod(s, key, Vector(p).lerp(Vector(q), lo), Vector(p).lerp(Vector(q), hi), r, 14)
            x = p[0] + 0.144 * (1 if p[0] > 0 else -1)
            plate(s, "nc-zinc", 0, y, p[2], 0.381, 0.183, 0.128, 0.042, x)
            bolt(s, "nc-beam", 0, y - 0.071, p[2], 0.048, 0.143, p[0], 12)
            bolt(s, "nc-edge", 0, y + 0.069, p[2], 0.029, 0.028, p[0], 7)
        for start in (0.212, 0.771):
            for i in range(2):
                t = start + 0.029 * i
                rod(
                    s,
                    "nc-strap",
                    Vector(a).lerp(Vector(b), t),
                    Vector(a).lerp(Vector(b), t + 0.012),
                    0.032,
                    7,
                )


def nc_roof(rig, z, collar):
    # Six chords and alternating links meeting an annular crown.
    s = skin()
    turn(
        s,
        "nc-strap",
        [
            (collar, z - 0.266),
            (collar + 0.19, z - 0.253),
            (collar + 0.218, z - 0.228),
            (collar + 0.218, z - 0.049),
            (collar + 0.193, z - 0.037),
            (collar, z - 0.039),
        ],
        128,
        smooth=False,
    )
    finish(s, "nc-load-ring", rig)
    s = skin()
    brace(s, "nc-beam", radial(0, NC_R, z - 0.057), radial(0, collar + 0.128, z - 0.131), 0.204, 0.182)
    for d in (-1, 1):
        brace(
            s,
            "nc-strap",
            radial(0, collar + 0.144, z - 0.144),
            radial(d * pi / 3, NC_R, z - 0.074),
            0.114,
            0.121,
            b=0.009,
        )
        plate(s, "nc-beam", 0, collar + 0.62, z - 0.152, 0.121, 0.307, 0.928, 0.019, d * 0.204)
        for i in range(4):
            drum(s, "nc-zinc", 0.032, z - 0.044, z + 0.048, 6, (d * 0.047, -collar - 0.137 - 0.122 * i, 0))
    plate(s, "nc-edge", 0, collar + 0.35, z + 0.008, 0.663, 0.12, 0.369, 0.013)
    nc_set(s, rig, "nc-spokes", 6, pi / 6)


def nc_cage(rig, bays, collar):
    low, mid, top = bays
    nc_posts(rig, bays)
    s = skin()
    nc_cross(s, 0.035, low - 0.068, True, 0)
    nc_set(s, rig, "nc-lower-braces", 6)
    s = skin()
    nc_wires(s, mid, top)
    nc_set(s, rig, "nc-high-tension", 6)
    s = skin()
    nc_wires(s, low, mid)
    plate(s, "nc-edge", 0, NC_SPAN, mid, NC_R - 0.128, 0.128, 0.144, 0.011)
    part = finish(s, "nc-side-ties", rig, az=pi / 3)
    for i in (2, 4, 5):
        linked(part, rig, "nc-side-ties-" + str(i)).rotation_euler.z = i * pi / 3
    s = skin()
    reach = 6.164
    shoulder = 7.113
    nc_cross(s, low, mid, False, reach)
    for side in (-1, 1):
        brace(
            s,
            "nc-beam",
            radial(0, NC_SPAN, mid, side * (NC_R * 0.5)),
            radial(0, shoulder, mid, side * 0.223),
            0.344,
            0.182,
        )
        brace(
            s,
            "nc-edge",
            radial(0, NC_SPAN, mid, side * (NC_R * 0.5)),
            radial(0, shoulder, mid, side * 0.223),
            0.368,
            0.036,
        )
    hinge = (mid + low) / 2
    for h, r in ((hinge, reach), (mid, shoulder)):
        plate(s, "nc-edge", 0, r, h, 0.712, 0.246, 0.391, 0.017)
        axle(s, 0, r, h, 0.79, 0.074, "nc-strap")
    rod(s, "nc-strap", radial(0, reach, hinge), radial(0, shoulder, mid), 0.05, 18)
    for dx in (-0.238, 0.238):
        brace(
            s,
            "nc-strap",
            radial(0, 4.081, mid, dx * 0.619),
            radial(0, shoulder, mid, dx),
            0.074,
            0.099,
            b=0.009,
        )
        bolt(s, "nc-edge", 0, 4.051, mid, 0.262, 0.175, dx, 24)
    plate(s, "nc-beam", 0, 4.293, hinge, 0.689, 0.521, 0.28, 0.014)
    brace(s, "nc-cable", radial(0, 4.309, hinge), radial(0, reach, hinge), 0.106, 0.116)
    for z, r in ((mid, shoulder), (hinge, reach)):
        for dx in (-0.282, 0.282):
            bolt(s, "titanium", 0, r + 0.178, z, 0.035, 0.029, dx)
    nc_set(s, rig, "nc-load-bays", 2)
    nc_roof(rig, top, collar)
