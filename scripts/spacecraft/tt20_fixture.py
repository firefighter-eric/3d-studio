"""Removable cage. Beam spacing and hidden anchors follow the available views."""


def tt20_inner(rig):
    z = TT20_TABLE
    s = skin()
    p = radial(0, NC_R, 0)
    # Six pale columns and the black X-bay, visible before the upper
    # pipe rack and outer steelwork hid most of this part of the cage.
    drum(s, "nc-zinc", 0.176, 0.341, z, 48, p, 0.028)
    for h in (0.398, 3.741, 7.438, z - 0.155):
        nc_flange(s, 0, NC_R, h, 0.265, 0.155, "nc-zinc")
    plate(s, "nc-strap", 0, NC_R, 0.112, 0.703, 0.224, 0.824, 0.012)
    for k in range(14):
        h = 0.741 + k * 0.756
        plate(s, "tt20-rust", 0, NC_R + 0.174, h, 0.069, 0.082, 0.023, 0.009)
        for j in (-1, 1):
            bolt(s, "tt20-clean", 0, NC_R + 0.181, h + 0.022 * j, 0.011, 0.022, n=6)
    for h in (0.387, z - 0.089):
        plate(s, "nc-edge", 0, NC_R, h, 0.663, 0.419, 0.688, 0.022)
        for d in (-1, 1):
            plate(s, "nc-zinc", 0, NC_R, h, 0.061, 0.581, 0.623, 0.006, 0.267 * d)
            for x in (-0.242, 0.242):
                drum(s, "tt20-dull", 0.037, h + 0.189, h + 0.283, 6, (x, -NC_R + d * 0.216, 0))
    nc_set(s, rig, "tt20-posts", 6)
    s = skin()
    nc_cross(s, 0.585, z - 0.231, True, 0)
    # The white beam is an I-section with worn vertical stiffeners.
    for h in (0.267, z):
        for dh in (-0.227, 0.227):
            plate(s, "nc-zinc", 0, NC_SPAN, h + dh, NC_R - 0.065, 0.064, 0.481, 0.009)
        plate(s, "nc-zinc", 0, NC_SPAN, h, NC_R - 0.154, 0.457, 0.129, 0.008)
        for i in range(9):
            x = i * 0.655 - 2.62
            plate(s, "nc-worn" if i % 4 == 1 else "tt20-dull", 0, NC_SPAN, h, 0.047, 0.411, 0.408, 0.006, x)
            for d in (-1, 1):
                bolt(s, "tt20-iron", 0, NC_SPAN + 0.054, h + 0.153 * d, 0.026, 0.046, x + 0.076, 8)
    nc_set(s, rig, "tt20-inner-bays", 6, pi / 6)
    # An open radial reaction bed sits under the tank. Details below
    # the bottom clamp are inferred, kept separate on the hidden rig.
    s = skin()
    for h, r0, r1, w in (
        (TT20_BASE - 0.28, 1.063, 1.86, 0.226),
        (z, 1.446, 1.697, 0.217),
        (TT20_BASE + 1.74, 1.414, 1.55, 0.128),
    ):
        turn(
            s, "nc-edge", [(r0, h - w), (r1, h - w), (r1, h + w), (r0, h + w), (r0, h - w)], 144, smooth=False
        )
        ring(s, "nc-strap", r1, h + w, 0.023, 142)
    finish(s, "tt20-cradles", rig)
    s = skin()
    for h, r in ((TT20_BASE - 0.287, 1.652), (z - 0.077, 1.539)):
        brace(s, "nc-beam", (0, -NC_R + 0.044, h), (0, -r, h), 0.308, 0.328)
        for d in (-1, 1):
            plate(s, "nc-edge", 0, r + 0.091, h, 0.051, 0.399, 0.593, 0.007, d * 0.204)
            for i in range(4):
                drum(s, "tt20-steel", 0.022, h + 0.171, h + 0.223, 6, (d * 0.204, -r - 0.299 + i * 0.128, 0))
    brace(s, "nc-strap", (0, -NC_R, 0.586), (0, -1.706, TT20_BASE - 0.308), 0.241, 0.271)
    for z0, z1 in ((TT20_BASE - 0.192, TT20_BASE - 0.37), (TT20_BASE + 1.724, TT20_BASE + 1.762)):
        sleeved(
            s,
            (0, -5.706, z0),
            (0, -1.393, z1),
            0.112,
            (("nc-strap", 0, 0.431, 1.2), ("tt20-steel", 0.424, 0.739, 0.742), ("nc-edge", 0.736, 1, 1.24)),
        )
    plate(s, "nc-strap", 0, 1.391, TT20_BASE + 1.746, 0.244, 0.347, 0.45, 0.024)
    # Above the loading bed the tall ribs terminate at the deck.
    for i in (-1, 1):
        brace(
            s,
            "tt20-iron",
            (i * 0.138, -1.646, TT20_BASE - 0.302),
            (i * 0.138, -1.643, z - 0.085),
            0.115,
            0.12,
        )
    nc_set(s, rig, "tt20-load-bed", 6)


def tt20_outside(rig):
    s = skin()
    r = 9.158
    h = TT20_TABLE
    # Flat outer legs midway between the light-coloured uprights.
    for side in (-1, 1):
        plate(s, "nc-strap", 0, r, h * 0.451, 0.062, h * 0.896, 0.582, 0.008, side * 0.224)
    plate(s, "nc-beam", 0, r, h * 0.449, 0.397, h * 0.895, 0.082, 0.01)
    plate(s, "nc-edge", 0, r, 0.122, 0.872, 0.244, 1.095, 0.033)
    for a in (-0.343, 0.343):
        for j in range(5):
            drum(s, "tt20-dull", 0.046, 0.221, 0.316, 6, (a, -r + (j - 2) * 0.203, 0), 0.004)
    for k in range(4):
        z = h - 1.731 - k * 2.186
        plate(s, "nc-edge", 0, r, z, 0.516, 0.347, 0.726, 0.01)
        for e in (-1, 1):
            plate(s, "nc-strap", 0, r, z + 0.177 * e, 0.582, 0.054, 0.781, 0.007)
            for d in (-1, 1):
                bolt(s, "tt20-iron", 0, r + 0.35, z + 0.104 * e, 0.023, 0.037, 0.166 * d)
        # Loading arms and sloping upper tie, inboard ends at main posts.
        for d in (-1, 1):
            angle = d * pi / 6
            q = radial(angle, NC_R, z + 0.353)
            start = radial(0, r, z, 0.168 * d)
            end = radial(angle, NC_R, z - 0.431)
            brace(s, "nc-strap", start, q, 0.221, 0.262)
            brace(s, "nc-edge", start, end, 0.212, 0.203)
            plate(s, "nc-beam", angle, NC_R, z, 0.457, 0.988, 0.509, 0.012)
            for z1 in (q[2], end[2]):
                bolt(s, "nc-edge", angle, NC_R + 0.233, z1, 0.103, 0.158, n=21)
                bolt(s, "tt20-steel", angle, NC_R + 0.374, z1, 0.061, 0.044)
    for d in (-1, 1):
        q = radial(d * pi / 6, NC_R, h - 0.028)
        brace(s, "nc-beam", radial(0, r, h - 1.426), q, 0.371, 0.311)
        brace(
            s,
            "nc-edge",
            radial(d * pi / 6, NC_R + 0.109, h - 0.994),
            radial(d * pi / 6, NC_R + 0.168, h - 0.066),
            0.492,
            0.216,
            d * pi / 6,
        )
        for i in range(4):
            bolt(s, "tt20-iron", d * pi / 6, NC_R + 0.204, h - 0.779 + 0.184 * i, 0.048, 0.104, d * 0.146)
    for k in range(2):
        z = h - 1.717 - k * 6.614
        rod(s, "nc-cable", radial(0, r - 0.833, z), (0, -r + 0.813, z - 2.276), 0.013, 9)
        for end in (z, z - 2.276):
            plate(s, "nc-strap", 0, r - 0.772, end, 0.048, 0.086, 1.538, 0.005)
    nc_set(s, rig, "tt20-outer-legs", 6, pi / 6)


def tt20_walk(rig):
    s = skin()
    z = TT20_TABLE + 0.316
    # Open mesh gallery. The grating remains see-through when seen from
    # above and the lower beams are still visible between the treads.
    for k in range(46):
        r = 3.686 + 0.0316 * k
        plate(s, "tt20-iron", 0, r, z - 0.016, r * 1.152, 0.052, 0.012, 0.002)
    for k in range(48):
        a = (k + 0.5) * pi / 144 - pi / 6
        brace(
            s,
            "tt20-steel",
            radial(a, 3.666 / cos(a), z + 0.014),
            radial(a, 5.127 / cos(a), z + 0.014),
            0.009,
            0.017,
            a,
            0.002,
        )
    for r in (3.685, 4.523, 5.115):
        plate(s, "nc-edge", 0, r, z - 0.067, r * 1.156, 0.161, 0.082, 0.009)
    for x in (-1.857, -1.018, 0, 1.018, 1.857):
        plate(s, "nc-beam", 0, 4.361, z - 0.128, 0.131, 0.226, 1.613, 0.012, x)
        plate(s, "nc-strap", 0, 4.361, z - 0.209, 0.174, 0.061, 1.629, 0.008, x)
    for i in range(5):
        x = (i - 2.5) * 1.162
        plate(s, "tt20-dull", 0, NC_SPAN, z + 0.599, 0.057, 1.297, 0.051, 0.007, x)
        plate(s, "tt20-iron", 0, NC_SPAN, z + 0.056, 0.117, 0.261, 0.092, 0.014, x)
        for dz in (-0.042, 0.123):
            bolt(s, "tt20-clean", 0, NC_SPAN + 0.037, z + dz, 0.019, 0.031, x)
    for h in (0.049, 0.718, 1.251):
        plate(s, "tt20-dull", 0, NC_SPAN, z + h, 5.809, 0.062, 0.066, 0.007)
    nc_set(s, rig, "tt20-grating", 6, pi / 6)
    # Narrow walkway from the access stair to the platform.
    s = skin()
    for j in range(37):
        plate(s, "tt20-iron", 0, 1.599 + 0.059 * j, z - 0.022, 1.128, 0.092, 0.032, 0.007)
    for d in (-1, 1):
        plate(s, "tt20-steel", 0, 2.634, z - 0.042, 0.081, 0.146, 2.438, 0.007, d * 0.528)
        for h in (0.538, 1.116):
            plate(s, "tt20-dull", 0, 2.634, z + h, 0.038, 0.034, 2.411, 0.008, d * 0.528)
        for r in (1.501, 2.703, 3.759):
            plate(s, "tt20-dull", 0, r, z + 0.49, 0.041, 1.29, 0.048, 0.004, d * 0.528)
    finish(s, "tt20-access", rig, az=-pi / 2)
    s = skin()
    a = 0.708
    # Ladder with two small tie brackets high on the right-hand rail.
    r = 4.746
    for x in (-0.283, 0.283):
        plate(s, "tt20-iron", a, r, z + 0.342, 0.053, 4.238, 0.062, 0.006, x)
        for h in (0.259, 1.107, -1.416):
            plate(s, "tt20-iron", a, r + 0.132, z + h, 0.083, 0.08, 0.406, 0.005, x)
            plate(s, "tt20-dull", a, r + 0.343, z + h, 0.18, 0.138, 0.037, 0.007, x)
    for j in range(14):
        h = z - 1.752 + j * 0.305
        rod(s, "tt20-dull", radial(a, r, h, -0.285), radial(a, r, h, 0.285), 0.019, 15)
    # A blue-grey accumulator is visible on the near edge of the deck.
    a = 0.413
    r = 4.718
    p = radial(a, r, 0)
    turn(
        s,
        "tt20-primer",
        [
            (0, z + 0.169),
            (0.204, z + 0.171),
            (0.283, z + 0.231),
            (0.317, z + 0.336),
            (0.317, z + 2.008),
            (0.293, z + 2.061),
            (0.218, z + 2.124),
            (0.088, z + 2.155),
            (0.054, z + 2.158),
            (0, z + 2.158),
        ],
        64,
        p,
    )
    for h in (0.347, 2.004):
        ring(s, "tt20-iron", 0.315, z + h, 0.013, 66, 8, p)
    for h, v, c in ((2.138, 2.294, 0.018), (2.28, 2.336, 0.049), (2.335, 2.369, 0.059)):
        drum(s, "nc-strap" if c > 0.043 else "tt20-dull", c, z + h, z + v, 18, p)
    for dx in (-0.187, 0.187):
        plate(s, "tt20-steel", a, r, z + 0.114, 0.083, 0.314, 0.292, 0.017, dx)
        for h in (0.628, 1.626):
            bolt(s, "tt20-iron", a, r + 0.217, z + h, 0.038, 0.086, dx, 14)
    for d in (-1, 1):
        pipe(
            s,
            "tt20-iron",
            [
                radial(a, r, z + 0.763, d * 0.283),
                radial(a, r - 0.02, z + 0.844, d * 0.607),
                radial(a, r - 0.074, z + 0.589, d * 0.736),
                radial(a, r - 0.098, z - 0.143, d * 0.772),
            ],
            0.021,
            16,
        )
    finish(s, "tt20-gallery-fittings", rig)


def tt20_services(top):
    s = skin()
    # External valve service branch and the downturned elbow at left.
    pipe(
        s,
        "tt20-steel",
        [
            (-0.153, 0.082, 0.892),
            (-0.587, 0.248, 0.716),
            (-1.497, 0.225, 0.618),
            (-1.749, 0.161, 0.652),
            (-1.865, 0.153, 0.616),
            (-1.914, 0.161, 0.451),
            (-1.917, 0.149, 0.235),
        ],
        0.086,
        32,
    )
    tt20_joint(s, (-1.913, 0.146, 0.262), (0, 0, 1), 0.132, 0.012, 8)
    for x in (-1.168, -1.549):
        box(s, "tt20-iron", (x, 0.194, 0.322), (0.092, 0.126, 0.684), bevel=0.008)
        box(s, "tt20-steel", (x, 0.197, 0.556), (0.175, 0.244, 0.069), bevel=0.007)
        box(s, "tt20-steel", (x, 0.172, 0.03), (0.187, 0.256, 0.058), bevel=0.006)
    finish(s, "tt20-side-elbow", top)


def tt20_platform_lines(rig):
    s = skin()
    for x in (-1.989, -1.849):
        rod(s, "tt20-signal", (x, 0.148, 0.252), (x, 0.148, -1.704), 0.022, 12)
    for j in range(6):
        h = 0.071 - j * 0.339
        box(s, "tt20-iron", (-1.915, 0.144, h), (0.215, 0.064, 0.035), bevel=0.006)
    for x, y in ((1.095, -0.471), (1.358, -0.172)):
        box(s, "tt20-iron", (x, y, 0.176), (0.084, 0.078, 0.349), bevel=0.01)
        box(s, "tt20-steel", (x, y, 0.014), (0.158, 0.142, 0.047), bevel=0.007)
    for i, mat in enumerate(("tt20-clean", "tt20-line", "nc-strap")):
        t = 0.089 * i
        pipe(
            s,
            mat,
            [
                (0.641, -0.218 + t, 0.014),
                (0.741, -0.379 + t, 0.138),
                (1.258, -0.346 + t, 0.081),
                (1.701, -0.195 + t, -0.029),
                (2.131, -0.164 + t, -0.172),
                (2.512, -0.217 + t, -0.306),
                (2.678, -0.206 + t, -0.629),
                (2.724, -0.304 + t, -1.643),
                (3.637, -0.325 + t, -1.815),
            ],
            0.034 - i * 0.006,
            17,
        )
    for r, x in ((2.09, 0.171), (2.673, 0.243), (3.677, 0.264)):
        plate(s, "nc-edge", pi / 2, r, -1.711, 0.347, 0.133, 0.154, 0.015, -x)
        if r < 3.11:
            plate(s, "tt20-iron", pi / 2, r, -0.997, 0.144, 1.332, 0.092, 0.011, -x)
            plate(s, "tt20-steel", pi / 2, r, -0.347, 0.313, 0.046, 0.113, 0.008, -x)
    for x in (-0.34, -0.174):
        pipe(
            s,
            "tt20-line",
            [
                (1.14, x, 0.067),
                (1.664, x, 0.025),
                (1.898, x, -0.167),
                (1.967, x, -0.532),
                (2.697, x, -1.432),
                (2.715, x, -1.62),
            ],
            0.014,
            12,
        )
    finish(s, "tt20-service-lines", rig, at=(0, 0, TT20_BASE + TT20_END), az=-0.174)
    s = skin()
    # Right-hand bridge immediately below the instrument hoses.
    for k in range(38):
        plate(s, "tt20-iron", 0, 1.568 + 0.059 * k, -1.732, 0.947, 0.083, 0.027, 0.005, -0.212)
    for d in (-1, 1):
        plate(s, "nc-beam", 0, 2.682, -1.781, 0.091, 0.159, 2.41, 0.014, -0.212 + d * 0.451)
    finish(s, "tt20-gallery-bridge", rig, at=(0, 0, TT20_BASE + TT20_END), az=pi / 2 - 0.174)


def landing_tank_trial(root):
    tank = node("tt20-tank", root, at=(0, 0, TT20_BASE))
    rig = node("test-stand", root)
    cap = node("tt20-valves", tank, at=(0, 0, TT20_END), az=-0.174)
    tt20_wrap(tank)
    tt20_foot(tank)
    tt20_shoulder(tank)
    tt20_hub(cap)
    tt20_heads(cap)
    tt20_services(cap)
    tt20_platform_lines(rig)
    tt20_inner(rig)
    tt20_outside(rig)
    tt20_walk(rig)
