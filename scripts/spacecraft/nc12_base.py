"""NC12 lower cradle, support plates and temporary chains; measurements from the return trip."""

NC12_DECK = 4.92


def nc12_pier(rig):
    s = skin()
    # The section below the cylindrical flange includes cut-outs between
    # the outriggers. The inspector can look up through the open centre.
    turn(
        s,
        "nc-beam",
        [
            (4.228, -0.655),
            (4.558, -0.655),
            (4.567, -0.603),
            (4.411, -0.593),
            (4.411, -0.129),
            (4.588, -0.117),
            (4.592, -0.029),
            (4.321, -0.019),
            (4.321, -0.088),
            (4.29, -0.088),
            (4.29, -0.611),
            (4.228, -0.614),
            (4.228, -0.655),
        ],
        198,
        smooth=False,
    )
    for z in (-0.118, -0.6):
        ring(s, "nc-edge", 4.521, z, 0.034, 216)
    finish(s, "nc12-receiver", rig)
    s = skin()
    # Transverse stiffeners and the clamp bolts around the circular flange.
    for i in range(4):
        a = i * tau / 144
        for z, r, h in ((-0.078, 4.541, 0.049), (-0.679, 4.477, 0.05)):
            drum(s, "nc-worn", 0.024, z, z + h, 6, radial(a, r, 0))
        bolt(s, "nc-edge", a, 4.391, -0.296, 0.023, 0.045, n=6)
    plate(s, "nc-edge", 0, 4.472, -0.361, 0.035, 0.492, 0.169, 0.009)
    nc_set(s, rig, "nc12-webs", 36)
    s = skin()
    # Stepped legs at the vertices. The legs are box sections with
    # bolted splice plates, saddle ribs and triangular outer cheeks.
    for h, w, t, r, d in (
        (-0.861, 0.804, 0.054, 5.507, 2.491),
        (-0.539, 0.903, 0.069, 5.812, 1.01),
        (-1.258, 0.897, 0.053, 5.314, 1.784),
        (-4.078, 0.807, 0.079, 5.414, 1.189),
        (-4.846, 0.926, 0.148, 5.431, 1.321),
    ):
        plate(s, "nc-beam", 0, r, h, w, t, d, 0.008)
    plate(s, "nc-beam", 0, 5.443, -2.54, 0.401, 3.271, 0.458, 0.009)
    for d in (-1, 1):
        x = d * 0.198
        brace(s, "nc-beam", (x, -4.638, -1.033), (x, -6.442, -1.033), 0.026, 0.414, b=0.005)
        brace(s, "nc-edge", (x, -5.441, -2.157), (x, -4.632, -1.154), 0.043, 0.326, b=0.007)
        brace(s, "nc-beam", (x, -5.812, -1.509), (x, -6.639, -0.826), 0.037, 0.24, b=0.007)
        plate(s, "nc-edge", 0, 5.493, -2.672, 0.052, 2.814, 0.532, 0.006, x)
        plate(s, "nc-edge", 0, 5.591, -0.692, 0.043, 0.287, 0.756, 0.008, x)
    for dx in (-0.331, 0.331):
        for y in (5.639, 5.94):
            drum(s, "nc-worn", 0.043, -0.625, -0.518, 6, (dx, -y, 0))
            drum(s, "nc-edge", 0.027, -0.666, -0.625, 12, (dx, -y, 0))
    plate(s, "nc-beam", 0, 5.513, -4.464, 0.725, 0.646, 0.808, 0.022)
    plate(s, "nc-edge", 0, 5.935, -4.435, 0.381, 0.802, 0.053, 0.013)
    for i in range(2):
        for j in range(5):
            x = (i - 0.5) * 0.247
            z = -4.719 + 0.144 * j
            bolt(s, "nc-strap", 0, 5.955, z, 0.038, 0.018, x, 12)
            bolt(s, "nc-worn", 0, 5.967, z, 0.022, 0.021, x)
    for z in (-1.909, -2.956):
        plate(s, "nc-edge", 0, 5.718, z, 0.146, 0.151, 0.19, 0.016)
        bolt(s, "nc-worn", 0, 5.804, z, 0.046, 0.018, n=12)
    nc_set(s, rig, "nc12-cradle-posts", 6, pi / 6)


def nc12_sill(rig):
    s = skin()
    # Six open A-shaped bays with exposed beam flanges.
    for z, y, w, h, d in (
        (-1.059, NC_SPAN - 0.136, 5.677, 0.436, 0.087),
        (-4.452, NC_SPAN - 0.136, 5.677, 0.706, 0.078),
    ):
        plate(s, "nc-beam", 0, y, z, w, h, d, 0.008)
        for sign in (-1, 1):
            plate(s, "nc-edge", 0, y, z + sign * h / 2, w, 0.059, 0.597, 0.009)
        for x in (-2.119, -1.671, 1.671, 2.119):
            plate(s, "nc-beam", 0, y, z, 0.023, h, 0.521, 0.004, x)
    for d in (-1, 1):
        p = Vector((d * 1.94, -4.558, -4.142))
        q = Vector((d * 0.251, -4.119, -0.69))
        brace(s, "nc-beam", p, q, 0.512, 0.063, b=0.005)
        for e in (-1, 1):
            t = Vector((d * 0.228 * e, 0, 0.11 * e))
            brace(s, "nc-edge", p + t, q + t, 0.032, 0.413, b=0.004)
        for i in range(3):
            for j in range(2):
                px = p.lerp(q, 0.614 + i * 0.029)
                bolt(s, "nc-worn", 0, -px.y + 0.027, px.z, 0.019, 0.027, px.x + (j - 0.5) * 0.233)
        brace(s, "nc-beam", (2.41 * d, -4.876, -4.105), (0.54 * d, -4.315, -0.634), 0.117, 0.113)
        brace(s, "nc-edge", (0.54 * d, -4.316, -0.639), (0.535 * d, -4.812, -1.217), 0.217, 0.232)
        plate(s, "nc-worn", 0, 5.124, -4.401, 0.468, 1.033, 0.044, 0.008, 2.345 * d)
        for dx in (-0.161, 0.161):
            for j in range(6):
                x = 2.345 * d + dx
                bolt(s, "nc-strap", 0, 5.139, -4.818 + 0.163 * j, 0.034, 0.017, x, 12)
                bolt(s, "nc-edge", 0, 5.151, -4.818 + 0.163 * j, 0.026, 0.019, x)
        # Link ears for the transport tie-downs.
        for k in (-1, 1):
            plate(s, "nc-edge", 0, 5.093, -4.094, 0.045, 0.246, 0.354, 0.017, 2.039 * d + 0.072 * k)
        axle(s, 0, 5.202, -4.077, 0.231, 0.047, "nc-worn", d * 2.039)
    nc_set(s, rig, "nc12-a-bays", 6)
    s = skin()
    plate(s, "nc-worn", 0, 4.913, -4.397, 3.949, 0.389, 0.044, 0.008)
    for x in (-1.802, -0.712, 0.765, 1.78):
        plate(s, "nc-tack", 0, 4.935, -4.513, 0.197, 0.035, 0.01, 0.004, x)
    nc_set(s, rig, "nc12-unpainted", 2)
    # Visible orientation stencils on the near outrigger pair.
    s = skin()
    for dx, u, v in ((-2.416, 0.126, 0.024), (-2.416, 0.026, 0.131)):
        plate(s, "nc-white", 0, 5.16, -4.747, u, v, 0.009, 0.003, dx)
    for h in (-4.812, -4.686):
        plate(s, "nc-white", 0, 5.16, h, 0.122, 0.025, 0.008, 0.002, -2.251)
    brace(s, "nc-white", (-2.303, -5.16, -4.807), (-2.197, -5.16, -4.691), 0.026, 0.012, b=0.003)
    p = [(2.31, -5.159, -4.813), (2.31, -5.159, -4.676), (2.37, -5.159, -4.676)]
    for a in circle(0, pi, 12)[1:]:
        p.append((2.37 + 0.068 * sin(a), -5.159, -4.745 + 0.069 * cos(a)))
    tube(s, "nc-white", p + [p[0]], 0.013, 8)
    finish(s, "nc12-stencil", rig)


def nc12_chains(rig):
    # Temporary slack links in the wide bay. Alternate the plane of
    # the oval so the chain reads correctly from underneath as well.
    s = skin()
    path = []
    for sign in (1, -1):
        for t in circle(-pi / 2, pi / 2, 12):
            path.append((sign * (0.024 + 0.036 * cos(t)), 0, sign * 0.036 * sin(t)))
    tube(s, "nc-worn", path + [path[0]], 0.0088, 9, caps=False)
    g = node("nc12-chain", rig)
    first = finish(s, "nc12-link-1", g)
    for i in range(48):
        p = first if not i else linked(first, g, "nc12-link-" + str(i + 1))
        x = i / 47 * 4.078 - 2.039
        p.location = (x, -5.248 - 0.164 * (1 - (x / 2.039) ** 2), -4.078 - 0.514 * (1 - (x / 2.039) ** 2))
        p.rotation_euler.y = -0.246 * x
        p.rotation_euler.x = (i % 2) * pi / 2 + 0.19
        p.rotation_euler.z = 0.079 * x
    linked(g, rig, "nc12-rear-chain").rotation_euler.z = pi


def nc12_base(rig):
    nc12_pier(rig)
    nc12_sill(rig)
    nc12_chains(rig)
