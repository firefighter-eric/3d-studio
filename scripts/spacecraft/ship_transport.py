"""Low black STR and extended pair of SPMTs, reconstructed for Ship 43.

+Y along the trailers, lee plumbing facing the short unpowered end.
Nozzle clearance and the six shoe faces refer to the companion S43 GLB.
"""

STR_BASE = 3.926
STR_TOP = STR_BASE + 0.0055
STR_TRACK = 4.298
STR_LENGTH = 22.4
STR_LEG_X = 6.352
STR_LEG_Y = 1.983

finishes.update(
    {
        "str-blue": ("232630", 0.415, 0.395),
        "str-edge": ("4c525d", 0.517, 0.362),
        "str-flat": ("353a46", 0.336, 0.468),
        "str-cover": ("2a2e39", 0.383, 0.407),
        "str-shine": ("79808a", 0.731, 0.372),
        "str-primer": ("464c58", 0.562, 0.436),
        "str-dull": ("847e76", 0.577, 0.514),
        "str-accent": ("a9b2b8", 0.699, 0.395),
        "str-vent": ("171a22", 0.322, 0.586),
        "str-pin": ("b9b4ad", 0.731, 0.408),
        "str-damper": ("24262b", 0.094, 0.619),
        "str-teal": ("384e59", 0.507, 0.394),
        "str-deck": ("1f222b", 0.364, 0.511),
        "str-latch": ("bd8c52", 0.536, 0.374),
        "str-taillight": ("aac6e4", 0.213, 0.222),
    }
)


def str_annulus(s, key, rin, rout, z, h, n=192):
    turn(s, key, [(rin, z), (rout, z), (rout, z + h), (rin, z + h), (rin, z)], n, smooth=False)


def str_crown(stand):
    # Radial ribs run from the lower foot ring up to a narrow lip just
    # below the heat shield. Keep the inside of the opening clear.
    s = skin()
    for key, r, w, z, h in (
        ("str-blue", 4.226, 0.163, 1.889, 1.849),
        ("str-edge", 4.19, 1.423, 1.799, 0.105),
        ("str-flat", 5.467, 0.116, 1.862, 1.129),
        ("str-cover", 4.648, 0.103, 2.615, 1.069),
        ("str-edge", 4.214, 0.811, 3.642, 0.117),
        ("str-blue", 4.338, 0.396, 3.749, 0.123),
        ("str-shine", 4.347, 0.331, 3.867, 0.038),
    ):
        str_annulus(s, key, r, r + w, z, h)
    for r, z in ((4.225, 1.908), (4.226, 3.537), (4.751, 3.513), (5.583, 2.911), (5.582, 1.994)):
        ring(s, "str-edge", r, z, 0.019, 160, 6)
    for j in range(48):
        a = j * pi / 24
        sb_line(s, "str-flat", radial(a, 4.329, 2.401), radial(a, 5.462, 2.401), 0.035, 0.951)
        plate(s, "str-blue", a, 4.55, 3.308, 0.052, 0.733, 0.467)
        sb_line(s, "str-edge", radial(a, 5.531, 2.904), radial(a, 4.803, 3.618), 0.054, 0.112)
        for t in (2.053, 2.831):
            bolt(s, "str-shine", a, 5.58, t, 0.024, 0.022, 0, 8)
        for r in (4.911, 4.265):
            drum(s, "str-shine", 0.023, 3.753, 3.773, 6, radial(a, r, 0))
    # Curved shrouds divided into 24 removable panels. Each panel ends
    # at the radial seam and is folded back in along its sloping sides.
    for j in range(24):
        a = j * pi / 12 - 0.128
        b = j * pi / 12 + 0.128
        key = "str-flat" if j in (3, 9, 16, 19, 20) else "str-cover"
        turn(
            s,
            key,
            [(5.55, 2.893), (5.606, 2.923), (5.587, 2.982), (4.987, 3.676), (4.938, 3.711)],
            12,
            arc=(a, b),
        )
        for u in (a + 0.017, b - 0.017):
            for r, z in ((5.523, 3.063), (5.082, 3.559)):
                p = radial(u, r, z)
                v = radial(u, r + 0.024, z + 0.019)
                rod(s, "str-shine", p, v, 0.02, 6)
        if j % 3 == 0:
            plate(s, "str-primer", a + 0.128, 5.591, 2.384, 0.917, 0.677, 0.047, 0.012)
            plate(s, "str-blue", a + 0.128, 5.627, 2.379, 0.864, 0.618, 0.047, 0.012)
            plate(s, "str-shine", a + 0.128, 5.658, 2.561, 0.173, 0.057, 0.041)
    finish(s, "str-cradle", stand)


def str_shoe(stand):
    s = skin()
    a = pi / 6
    # Stand the shoe on a shallow bridge between two stiffeners. Inner
    # gussets stop short of all three vacuum nozzle bells.
    for r, z, w, d, h, key in (
        (4.312, 3.766, 0.91, 0.339, 0.221, "str-flat"),
        (4.311, 3.869, 0.83, 0.306, 0.067, "str-edge"),
        (4.314, 3.907, 0.761, 0.286, 0.025, "str-dull"),
        (4.265, STR_TOP - 0.006, 0.514, 0.178, 0.012, "str-accent"),
    ):
        plate(s, key, 0, r, z, w, h, d, 0.005)
    for d in (-1, 1):
        for i in range(4):
            drum(s, "str-accent", 0.025, 3.867, 3.899, 8, (d * (0.079 + 0.107 * i), -4.826, 0))
        box(s, "str-blue", (0.477 * d, -4.815, 3.804), (0.122, 0.357, 0.145), bevel=0.024)
        box(s, "str-edge", (0.239 * d, -4.204, 3.514), (0.127, 0.187, 0.38), bevel=0.017)
    master = finish(s, "str-shoe-01", stand, az=a)
    for i in range(1, 6):
        node(f"str-shoe-{i + 1:02d}", stand, az=a + pi * i / 3, data=master.data)


def str_side_leg(stand):
    # Four side feet on suspended jacks; actuators stay outside the tyre
    # envelope, under the flaps. Raised bellows and bolt circles are visible.
    s = skin()
    for r, lo, hi, key in (
        (0.442, 0.121, 0.206, "str-damper"),
        (0.442, 0.201, 0.268, "str-primer"),
        (0.317, 0.259, 0.384, "str-flat"),
        (0.225, 0.38, 0.977, "str-pin"),
        (0.321, 0.834, 2.573, "str-blue"),
        (0.372, 0.849, 0.931, "str-shine"),
        (0.371, 2.445, 2.561, "str-edge"),
        (0.236, 2.542, 2.799, "str-blue"),
    ):
        drum(s, key, r, lo, hi, 40, bevel=0.016)
    for i in range(12):
        a = i * tau / 12
        for z, r in ((0.261, 0.368), (0.921, 0.341), (2.561, 0.331)):
            drum(s, "str-shine", 0.018, z, z + 0.037, 6, radial(a, r, 0))
        ring(s, "str-vent", 0.247, 0.426 + i * 0.033, 0.021, 36, 6)
    for k in (-1, 1):
        y = 0.39 * k
        box(s, "str-blue", (-0.101, y, 1.826), (0.913, 0.103, 1.351), bevel=0.027)
        box(s, "str-primer", (-0.613, y, 2.195), (0.671, 0.123, 1.073), bevel=0.016)
        rod(s, "str-edge", (0.133, y, 2.069), (0.133, y + k * 0.123, 2.069), 0.149, 22)
        rod(s, "str-shine", (0.133, y + k * 0.11, 2.069), (0.133, y + k * 0.137, 2.069), 0.093, 14)
        box(s, "str-primer", (-0.223, y + 0.098 * k, 2.193), (0.313, 0.085, 0.804), bevel=0.014)
        for h in (1.852, 2.504):
            rod(s, "mt-metal", (-0.204, y + 0.088 * k, h), (-0.204, y + 0.16 * k, h), 0.045, 6)
        pipe(
            s,
            "mt-hose",
            [
                (0.337, k * 0.086, 1.036),
                (0.453, k * 0.131, 1.527),
                (0.49, k * 0.131, 2.567),
                (0.188, k * 0.112, 2.693),
                (-0.438, k * 0.192, 2.687),
            ],
            0.029,
        )
        sb_line(s, "str-blue", (-0.068, 0.447 * k, 1.914), (-1.668, 1.282 * k, 3.061), 0.213, 0.347)
    rod(s, "str-teal", (-0.05, -0.42, 2.248), (-0.05, 0.42, 2.248), 0.143, 22)
    box(s, "str-flat", (0.417, 0, 1.984), (0.066, 0.431, 0.618), bevel=0.024)
    box(s, "str-edge", (0.465, 0, 2.117), (0.051, 0.295, 0.183), bevel=0.015)
    for i in range(4):
        y = -0.107 + i * 0.071
        rod(s, "mt-stop" if i == 0 else "mt-lip", (0.487, y, 2.131), (0.509, y, 2.131), 0.021, 12)
    return finish(s, "str-landing-foot-01", stand, (STR_LEG_X, STR_LEG_Y, 0))


def str_end_leg(stand):
    s = skin()
    for r, lo, hi, key in (
        (0.311, 0.173, 0.267, "str-damper"),
        (0.254, 0.257, 0.404, "str-edge"),
        (0.149, 0.399, 1.498, "str-pin"),
        (0.227, 1.143, 2.741, "str-blue"),
        (0.293, 1.099, 1.262, "str-flat"),
    ):
        drum(s, key, r, lo, hi, 28, bevel=0.011)
    for j in range(11):
        ring(s, "str-blue", 0.171, 0.507 + j * 0.051, 0.022, 24, 6)
    for k in (-1, 1):
        x = k * 0.278
        sb_line(s, "str-primer", (x, -0.302, 1.578), (x, 1.177, 3.222), 0.146, 0.386)
        sb_line(s, "str-blue", (x, -0.237, 1.582), (x, 1.139, 1.79), 0.164, 0.253)
        rod(s, "mt-joint", (x, -0.138, 1.672), (x + 0.178 * k, -0.138, 1.672), 0.119, 24)
        rod(s, "mt-rim", (x + 0.185 * k, -0.138, 1.672), (x + 0.201 * k, -0.138, 1.672), 0.069, 6)
    return finish(s, "str-end-jack-01", stand, (2.136, -5.947, 0))


def str_girder(s, x, y):
    # Tapered gusset, low at the outside. The broad cap near the leading
    # edge of the rear flap and the side skirting are separate folded faces.
    pts = [(3.211, 1.595), (5.462, 1.595), (6.776, 2.324), (5.348, 3.144), (4.336, 3.852), (3.294, 3.047)]

    def v(u, t, z):
        return (x * u, y * (1.894 + 0.27 * t), z)

    for i in range(len(pts)):
        p, r = pts[i], pts[(i + 1) % len(pts)]
        cs = [[v(u, t, z) for u, z in (p, r)] for t in (-1, 1)]
        if x * y > 0:
            cs.reverse()
        loft(s, "str-primer" if i in (2, 3) else "str-blue", cs, closed=False, smooth=False)
    for t in (-1, 1):
        outline = [v(u, t, z) for u, z in pts]
        if x * y * t > 0:
            outline.reverse()
        offset = len(s["v"])
        s["v"].extend(outline)
        face(s, "str-flat", list(range(offset, offset + len(pts))))
        for j in range(8):
            u = 4.734 + j * 0.254
            h = 3.414 - (u - 4.734) * 0.568
            rod(s, "str-shine", v(u, t, h), v(u, 1.132 * t, h), 0.025, 6)
    sb_line(s, "str-edge", v(6.814, 0, 2.363), v(4.379, 0, 3.866), 0.632, 0.073)
    # Angled side plate and recessed service seam seen above the wheels.
    sb_line(s, "str-primer", (x * 3.654, y * 3.235, 3.497), (x * 4.625, y * 5.344, 1.742), 0.953, 0.339)
    shell = [
        (3.673, 3.354, 3.518),
        (4.158, 2.868, 3.366),
        (5.156, 3.93, 1.768),
        (5.103, 5.322, 1.801),
        (4.652, 5.491, 1.812),
    ]
    rim = [(x * u, y * v, z) for u, v, z in shell]
    if x * y < 0:
        rim.reverse()
    loft(s, "str-flat", [[(u - 0.068 * x, v, z - 0.052) for u, v, z in rim], rim], caps=True, smooth=False)
    for p, q in zip(rim, rim[1:] + rim[:1]):
        rod(s, "str-edge", p, q, 0.024, 8)
    box(s, "str-blue", (x * 5.417, y * 0.984, 2.458), (0.312, 2.264, 1.275), bevel=0.047)
    box(s, "str-cover", (x * 5.594, y * 0.984, 2.48), (0.051, 1.686, 1.071), bevel=0.019)
    for j in range(7):
        for h in (2.065, 2.906):
            rod(
                s,
                "str-shine",
                (x * 5.613, y * (0.238 + 0.241 * j), h),
                (x * 5.63, y * (0.238 + 0.241 * j), h),
                0.018,
                6,
            )
    for k in (-1, 1):
        sb_line(
            s,
            "str-flat",
            (x * 3.631 + 0.27 * k, y * 3.224, 3.492),
            (x * 4.609 + 0.27 * k, y * 5.319, 1.766),
            0.092,
            0.508,
        )
    box(s, "str-blue", (x * 4.261, y * 3.372, 1.678), (2.139, 4.822, 0.294), bevel=0.062)
    for j in range(7):
        for k in (-1, 1):
            drum(s, "mt-alloy", 0.031, 1.811, 1.861, 6, (x * 4.261 + k * 0.962, y * (1.403 + j * 0.646), 0))


def str_frame(stand):
    foot = str_side_leg(stand)
    jack = str_end_leg(stand)
    s = skin()
    for i, (x, y) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1)), 1):
        if i > 1:
            node(
                f"str-landing-foot-{i:02d}",
                stand,
                (x * STR_LEG_X, y * STR_LEG_Y, 0),
                pi if x < 0 else 0,
                data=foot.data,
            )
            node(
                f"str-end-jack-{i:02d}", stand, (x * 2.136, -y * 5.947, 0), pi if y < 0 else 0, data=jack.data
            )
        str_girder(s, x, y)
    for k in (-1, 1):
        # Transverse ties and boarding ladders between the end jacks.
        for y in (3.331, 4.25):
            sb_line(s, "str-flat", (-4.926, k * y, 1.868), (4.926, k * y, 1.868), 0.331, 0.382, True)
        for x in (-0.421, 0.421):
            box(s, "str-accent", (x, 5.789 * k, 2.773), (0.078, 0.077, 2.161), bevel=0.011)
            for h in (1.902, 2.917, 3.616):
                sb_line(s, "str-edge", (x, 5.779 * k, h), (x, 4.614 * k, h), 0.051, 0.06)
        for j in range(8):
            h = 1.83 + j * 0.27
            rod(s, "str-pin", (-0.402, 5.801 * k, h), (0.402, 5.801 * k, h), 0.024, 12)
        for y in (2.588, 3.216, 4.996):
            for x in (-1, 1):
                sb_line(s, "str-blue", (x * 4.066, k * y, 1.743), (x * 2.151, k * 5.628, 2.176), 0.257, 0.303)
    finish(s, "str-box-girders", stand)


def str_station():
    s = skin()
    # Four compact packs ride on the deck ends. Straps go over the
    # casing, with detachable cables on the inward face and work lights.
    box(s, "str-blue", (0, 0, 0.095), (2.391, 2.117, 0.176), bevel=0.026)
    for i in (-1, 1):
        p = i * 0.536
        box(s, "str-cover", (p, 0, 0.672), (1.046, 1.806, 0.989), bevel=0.067)
        for k in (-1, 1):
            box(s, "str-vent", (p, k * 0.907, 0.666), (0.864, 0.091, 0.834), bevel=0.041)
            for j in range(12):
                box(
                    s, "str-primer", (p, k * 0.954, 0.331 + j * 0.058), (0.724, 0.044, 0.023), tilt=-0.328 * k
                )
        for d in (-1, 1):
            box(s, "str-edge", (p + 0.381 * d, 0, 0.711), (0.068, 1.976, 1.063), bevel=0.012)
            box(s, "str-primer", (p + 0.387 * d, 0, 1.247), (0.071, 1.981, 0.026))
        for y in (-0.51, 0.51):
            drum(s, "str-primer", 0.224, 1.162, 1.209, 32, (p, y, 0))
            drum(s, "str-edge", 0.153, 1.204, 1.222, 24, (p, y, 0))
            drum(s, "str-vent", 0.091, 1.219, 1.244, 8, (p, y, 0))
        box(s, "str-edge", (p, -1.04, 0.665), (0.527, 0.135, 0.329), bevel=0.038)
        box(s, "mt-day", (p, -1.109, 0.665), (0.44, 0.019, 0.254), bevel=0.009)
        for j in range(3):
            box(s, "str-shine", (p + (j - 1) * 0.104, -1.12, 0.665), (0.011, 0.013, 0.253))
        box(s, "str-flat", (p, -1.118, 0.851), (0.568, 0.204, 0.035))
        for j in range(4):
            u = p - 0.257 + 0.171 * j
            pipe(
                s,
                "mt-hose",
                [(u, 0.872, 0.37), (u, 1.041, 0.41), (u, 1.174, 0.514), (u, 1.442, 0.053), (u, 1.698, 0.047)],
                0.026,
            )
    for q in (-1, 1):
        box(s, "str-vent", (1.072 * q, 0, 0.671), (0.051, 1.497, 0.601), bevel=0.015)
        box(s, "str-flat", (1.101 * q, 0, 0.669), (0.048, 1.418, 0.511), bevel=0.014)
        for j in range(8):
            rod(
                s,
                "str-shine",
                (1.119 * q, -0.644 + j * 0.182, 0.489),
                (1.139 * q, -0.644 + j * 0.182, 0.489),
                0.037,
                6,
            )
    return s


def str_ramp():
    # Low sloping cowl outside the rear power pack. The amber pair at
    # deck height is separate from the silver transverse exhaust shroud.
    s = skin()
    for k in (-1, 1):
        for j in range(3):
            box(s, "str-accent", (1.182 * k, -0.679 - 0.891 * j, 1.318), (0.049, 0.855, 0.779), bevel=0.021)
            for t in (-1, 1):
                y = -0.678 - 0.891 * j + 0.319 * t
                box(s, "mt-metal", (1.214 * k, y, 1.591), (0.023, 0.041, 0.139))
                rod(s, "str-edge", (1.219 * k, y, 1.398), (1.232 * k, y, 1.398), 0.033, 6)
        # The cover is on raised rails on either side of the fan grilles.
        sb_line(s, "str-edge", (0.58 * k, -0.242, 1.855), (0.58 * k, -2.874, 1.855), 0.066, 0.119)
        a = (0.527 * k, -0.23, 2.051)
        b = (0.558 * k, -3.003, 1.958)
        sb_line(s, "str-accent", a, b, 1.073, 0.059)
        for y in (-2.686, -0.445):
            for t in (0.326, 0.704):
                box(s, "str-shine", ((t - 0.019) * k, y, 1.866), (0.055, 0.095, 0.312))
        box(s, "str-teal", (k * 1.19, -2.46, 1.418), (0.054, 0.867, 0.201), bevel=0.011)
        box(s, "mt-stop", (k * 1.183, -3.03, 1.184), (0.077, 0.226, 0.137), bevel=0.015)
    for j in range(11):
        box(s, "str-blue", (0, -0.319 - 0.256 * j, 2.081 - 0.0086 * j), (0.204, 0.204, 0.031))
    return s


def str_deck(root):
    rail = str_station()
    rack = str_ramp()
    for i, k in enumerate((-1, 1), 1):
        x = k * STR_TRACK
        for side in (-1, 1):
            pos = (x, side * 9.689, MT_DECK)
            label = "str-end-box-" + str(i) + ("-front" if side < 0 else "-rear")
            if i == 1 and side < 0:
                master = finish(rail, label, root, pos)
            else:
                node(label, root, pos, data=master.data)
        if i == 1:
            canopy = finish(rack, "str-cowl-01", root, (x, STR_LENGTH / 2, 0), pi)
        else:
            node("str-cowl-02", root, (x, STR_LENGTH / 2, 0), pi, data=canopy.data)
    s = skin()
    for k in (-1, 1):
        for j in range(16):
            y = MT_PITCH * (j - 7.5)
            x = k * STR_TRACK
            for t in (-1, 1):
                u = x + 1.071 * t
                box(s, "str-deck", (u, y, 1.533), (0.233, 1.383, 0.046), bevel=0.009)
                box(s, "str-cover", (u, y, 1.406), (0.339, 1.329, 0.149), bevel=0.018)
                for sgn in (-1, 1):
                    box(s, "str-shine", (u + 0.161 * t, y + 0.417 * sgn, 1.406), (0.022, 0.12, 0.038))
                if j % 4 in (0, 3):
                    drum(s, "str-edge", 0.091, 1.541, 1.652, 16, (u, y, 0))
                    drum(s, "mt-amber", 0.085, 1.639, 1.799, 20, (u, y, 0), bevel=0.025)
        for side in (-1, 1):
            for j in range(9):
                y = (6.104 + j * 0.274) * side
                box(s, "str-edge", (x, y, 1.536), (1.529, 0.018, 0.031))
            for h in (1.597, 1.644):
                rod(
                    s,
                    "mt-hose",
                    (x + 0.861 * k, 5.011 * side, h),
                    (x + 0.861 * k, 8.878 * side, h),
                    0.022,
                    10,
                )
    finish(s, "str-skids", root)


def ship_transport(root):
    mt_carrier(root, STR_TRACK, axles=16, rear_power=True)
    stand = node(
        "str-stand",
        root,
        vehicle="starship-s43",
        vehicleYaw=pi,
        aftFold=1.091,
        forwardFold=1.027,
        loadedBase=STR_BASE,
        padTop=STR_TOP,
        stations=6,
    )
    str_crown(stand)
    str_shoe(stand)
    str_frame(stand)
    str_deck(root)
