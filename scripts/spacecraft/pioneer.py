"""Small Falcon, from the single sea-level nozzle to the aluminium payload shell."""

finishes.update(
    {
        "brushed-aluminium": ("d1d3d6", 0.64, 0.344),
        "frosted-aluminium": ("e5e6e7", 0.29, 0.365),
        "tarnished-silver": ("9b9390", 0.78, 0.41),
        "niobium": ("827e79", 0.78, 0.36),
        "oxide-brown": ("784a35", 0.46, 0.62),
        "bell-steel": ("75777a", 0.82, 0.35),
    }
)


def early_merlin(motor, open_frame=True):
    # Early open mounting frame. Keep the pump, downturned exhaust and supports visible.
    pivot = bell(motor, 0.469, 1.039, lining="oxide-brown")
    s = skin()
    turn(
        s,
        "bell-steel",
        [
            (0.194, -0.106),
            (0.194, 0.026),
            (0.231, 0.109),
            (0.22, 0.29),
            (0.191, 0.352),
            (0.191, 0.53),
            (0.205, 0.54),
            (0.211, 0.582),
            (0.142, 0.61),
        ],
        72,
    )
    drum(s, "titanium", 0.116, 0.558, 0.861, 48, bevel=0.026)
    for i, z in enumerate((0.074, 0.138, 0.186, 0.203, 0.316, 0.507, 0.536, 0.561)):
        ring(s, "copper" if i % 5 == 1 else "steel", 0.224 if z < 0.32 else 0.204, z, 0.011, 56)
    for k in range(24):
        a = tau * k / 24
        rod(s, "brass", radial(a, 0.204, 0.544), radial(a, 0.204, 0.586), 0.009, 6)
    for d in (-1, 1):
        # Offset volutes and paired fluid lines.
        x = 0.294 * d
        loc = (x, 0.037, 0.47 + 0.083 * d)
        turn(
            s,
            "tarnished-silver",
            [
                (0, -0.174),
                (0.076, -0.167),
                (0.087, -0.119),
                (0.144, -0.113),
                (0.159, -0.045),
                (0.159, 0.064),
                (0.123, 0.089),
                (0.109, 0.202),
                (0.056, 0.223),
                (0.056, 0.282),
                (0.0, 0.287),
            ],
            40,
            loc,
        )
        for z, r in ((-0.096, 0.146), (0.032, 0.16), (0.077, 0.139), (0.174, 0.116)):
            ring(s, "rim", r, z, 0.009, 40, 8, loc)
        pipe(
            s,
            "steel",
            [(x, -0.029, 0.428), (x, -0.177, 0.233), (x, -0.18, 0.038), (x * 0.69, -0.146, -0.139)],
            0.051,
            16,
        )
        pipe(
            s,
            "titanium",
            [(x, 0.042, 0.667 + d * 0.083), (x, 0.055, 0.973), (d * 0.163, 0.116, 1.081), (0, 0.015, 1.173)],
            0.061,
            16,
        )
        for i in range(5):
            u = d * i * 0.019
            pipe(
                s,
                "brass" if i % 3 == 0 else "steel",
                [
                    (x, 0.105, 0.47),
                    (x + u, 0.237, 0.42),
                    (x + u, 0.221, 0.194),
                    (d * 0.174 + u, 0.176, -0.196),
                    (d * 0.173 + u, 0.185, -0.311),
                    (d * 0.116 + u * 0.68, 0.122, -0.361 - d * u * 0.48),
                ],
                0.007,
                8,
            )
        rod(s, "steel", (d * 0.164, -0.122, 0.048), (d * 0.163, -0.222, 0.048), 0.056, 24)
        rod(s, "engine-alloy", (d * 0.212, -0.146, -0.139), (d * 0.121, -0.09, -0.109), 0.053, 18)
        rod(s, "steel", (d * 0.445, -0.223, 0.868), (d * 0.474, -0.253, 0.92), 0.048, 20)
        rod(s, "titanium", (d * 0.474, -0.253, 0.92), (d * 0.582, -0.335, 1.233), 0.038, 20)
        for h in (0.232, 0.288, 0.345):
            ring(s, "steel", 0.049, h, 0.007, 22, 6, (d * 0.317, -0.172, 0))
        rod(s, "titanium", (d * 0.151, -0.172, 0.032), (d * 0.391, -0.215, 0.692), 0.036, 18)
        rod(s, "steel", (d * 0.391, -0.215, 0.692), (d * 0.475, -0.245, 0.905), 0.022, 16)
    exhaust = [
        (0.296, -0.092, 0.66),
        (0.453, -0.155, 0.677),
        (0.536, -0.125, 0.558),
        (0.536, -0.105, 0.172),
        (0.525, -0.068, -0.11),
        (0.533, -0.04, -0.447),
    ]
    pipe(s, "bell-steel", exhaust, 0.076, 28)
    for h in (-0.429, -0.181, 0.22, 0.364, 0.479):
        ring(s, "rim", 0.076, h, 0.007, 24, 6, (0.533, -0.055 if h < 0 else -0.11, 0))
    turn(
        s,
        "titanium",
        [(0.064, -0.42), (0.064, -0.486), (0.08, -0.486), (0.08, -0.405)],
        36,
        (0.533, -0.04, 0),
    )
    drum(s, "shadow", 0.067, -0.455, -0.449, 28, (0.533, -0.04, 0))
    for z in (-0.223, -0.286):
        rod(s, "engine-alloy", (0.39, -0.055, z), (0.51, -0.055, z), 0.022)
        rod(s, "steel", (0.215, 0.035, z), (0.399, -0.055, z), 0.016)
    ring(s, "titanium", 0.239, -0.354, 0.014, 80)
    if not open_frame:
        # The single-engine frame flares into an entire tank. On the 3 x 3
        # stage its upper mounting struts must stay inside one bay instead.
        s["v"] = [
            (x * k, y * k, z) for x, y, z in s["v"] for k in [1 - 0.62 * min(1, max(0, (z - 0.504) / 0.632))]
        ]
    finish(s, "merlin-pump-and-exhaust", pivot)
    if not open_frame:
        return
    truss = skin()
    for i in range(4):
        a = pi / 4 + i * pi / 2
        for d in (-1, 1):
            rod(truss, "titanium", radial(a, 0.239, 1.682), radial(a + d * 0.412, 0.756, 2.371), 0.032, 14)
        rod(truss, "steel", radial(a, 0.655, 2.302), radial(a, 0.808, 2.371), 0.067, 18)
        plate(truss, "steel", a, 0.788, 2.342, 0.154, 0.237, 0.092, 0.025)
        for dx in (-0.047, 0.047):
            bolt(truss, "titanium", a, 0.832, 2.304, 0.019, 0.018, dx)
    ring(truss, "engine-alloy", 0.243, 1.685, 0.065, 64)
    ring(truss, "titanium", 0.745, 2.351, 0.037, 96)
    finish(truss, "open-thrust-frame", motor)


def kestrel(upper, datum):
    engine = node("kestrel", upper, (0, 0, datum))
    pivot = bell(engine, 0.367, 0.98, vacuum=True, lining="niobium")
    s = skin()
    turn(s, "titanium", [(0.089, 0.016), (0.119, 0.072), (0.127, 0.25), (0.091, 0.291), (0.086, 0.402)], 48)
    for i in range(8):
        a = tau * (i + 0.5) / 8
        rod(s, "engine-alloy", radial(a, 0.113, 0.168), radial(a, 0.55, 0.576), 0.016, 12)
        pipe(
            s,
            "brass" if i % 2 else "steel",
            [
                radial(a, 0.097, -0.005),
                radial(a, 0.19, 0.041),
                radial(a, 0.226, 0.207),
                radial(a, 0.307, 0.354),
                radial(a, 0.323, 0.571),
            ],
            0.011,
            10,
        )
    for a in (pi / 4, pi * 1.25):
        loc = radial(a, 0.243, 0.311)
        turn(s, "titanium", [(0.031, -0.127), (0.082, -0.071), (0.086, 0.087), (0.042, 0.142)], 28, loc)
        for t in (-0.051, 0.061):
            ring(s, "steel", 0.087, t, 0.008, 28, 6, loc)
    ring(s, "steel", 0.123, 0.254, 0.022, 48)
    finish(s, "kestrel-mount-and-feed", pivot)


def early_interstage(parent, r, lo, hi):
    s = skin()
    turn(
        s,
        "carbon",
        [
            (r - 0.043, lo),
            (r - 0.018, lo),
            (r, lo + 0.026),
            (r, hi - 0.022),
            (r - 0.005, hi),
            (r - 0.036, hi),
            (r - 0.045, hi - 0.019),
            (r - 0.045, lo),
        ],
        160,
    )
    for z in (lo + 0.035, lo + 0.162, hi - 0.113, hi - 0.023):
        band(s, "carbon-satin", r + 0.004, z, 0.029, 160)
    for i in range(24):
        a = i * tau / 24
        plate(s, "ceramic-black", a, r - 0.056, (lo + hi) / 2, 0.024, hi - lo - 0.026, 0.029)
        if i % 3 == 0:
            plate(s, "carbon-satin", a, r + 0.002, hi - 0.122, 0.064, 0.206, 0.021, 0.008)
            bolt(s, "steel", a, r + 0.013, hi - 0.075, 0.011, 0.007)
        for z in (lo + 0.072, hi - 0.036):
            bolt(s, "titanium", a, r + 0.002, z, 0.008, 0.004)
    for a in (1.461, 4.53):
        hatch(s, a, hi - 0.422, 0.226, 0.267, r, "carbon-satin")
        plate(s, "carbon-satin", a, r + 0.017, lo + 0.44, 0.089, 0.692, 0.064, 0.022)
    finish(s, "composite-interstage", parent)


def small_tank(first, top, extended=False):
    s = skin()
    course = 9.51 if extended else 6.43
    turn(
        s,
        "brushed-aluminium",
        [(0, 2.096), (0.318, 2.136), (0.582, 2.232), (0.78, 2.346), (0.84, 2.42), (0.84, top - course)],
        160,
    )
    turn(
        s,
        "satin-tank" if extended else "frosted-aluminium",
        [
            (0.84, top - course),
            (0.84, top),
            (0.774, top + 0.06),
            (0.633, top + 0.15),
            (0.448, top + 0.244),
            (0.182, top + 0.304),
            (0, top + 0.32),
        ],
        160,
    )
    for i, z in enumerate(
        (
            2.413,
            2.532,
            3.95,
            *(
                (5.404, 6.858, top - course - 0.06, top - course, top - 7.98, top - 6.43)
                if extended
                else (top - 6.49, top - 6.43)
            ),
            top - 4.96,
            top - 3.28,
            top - 1.654,
            top - 0.146,
            top - 0.05,
        )
    ):
        ring(s, "seam" if i % 4 == 0 else "brushed-aluminium", 0.84, z, 0.0064, 128, 6)
    for i in range(48):
        a = i * tau / 48
        bolt(s, "titanium", a, 0.84, 2.481, 0.009, 0.007)
        bolt(s, "seam", a, 0.84, top - 0.098, 0.009, 0.005)
    for a in (pi * 0.495, pi * 1.495):
        plate(s, "brushed-aluminium", a, 0.85, (2.52 + top) / 2, 0.092, top - 2.52, 0.058, 0.021)
        for z in circle(2.71, top - 0.19, 19 if extended else 13):
            plate(s, "ivory", a, 0.873, z, 0.128, 0.039, 0.041, 0.012)
            for d in (-1, 1):
                bolt(s, "titanium", a, 0.894, z, 0.008, 0.006, 0.042 * d)
        for z in (2.855, top - 0.505):
            hatch(s, a - 0.347, z, 0.205, 0.226, 0.84, "brushed-aluminium")
        tube(
            s,
            "titanium",
            [
                radial(a, 0.877, 2.575),
                radial(a, 0.816, 2.345),
                radial(a, 0.607, 2.185),
                radial(a, 0.515, 1.969),
                radial(a, 0.339, 1.879),
            ],
            0.018,
        )
    finish(s, "rolled-first-stage", first)
    if extended:
        return
    ink = skin()
    for a in (0, pi):
        spacex(ink, a, 0.843, 5.25, 0.193, vertical=False, color="navy", base="brushed-aluminium")
    finish(ink, "early-horizontal-wordmark", first)


def small_upper(parent, station, shoulder):
    second = node("second-stage", parent)
    kestrel(second, station - 1.258)
    s = skin()
    turn(
        s,
        "brushed-aluminium",
        [
            (0.091, station + 0.108),
            (0.421, station + 0.194),
            (0.715, station + 0.299),
            (0.801, station + 0.463),
            (0.811, station + 0.645),
        ],
        128,
    )
    turn(
        s,
        "carbon-satin",
        [
            (0.804, station + 0.49),
            (0.804, station + 0.009),
            (0.834, station + 0.009),
            (0.84, station + 0.027),
            (0.84, station + 0.683),
        ],
        160,
    )
    turn(
        s,
        "ceramic-white",
        [
            (0.84, station + 0.669),
            (0.84, shoulder - 0.159),
            (0.823, shoulder - 0.113),
            (0.754, shoulder),
            (0.561, shoulder + 0.13),
            (0.29, shoulder + 0.196),
            (0.0, shoulder + 0.196),
        ],
        144,
    )
    for z in (station + 0.72, shoulder - 0.455, shoulder - 0.181):
        band(s, "ivory", 0.842, z, 0.029, 160)
    for i in range(12):
        a = i * tau / 12
        bolt(s, "steel", a, 0.839, station + 0.083, 0.013, 0.014)
        rod(s, "titanium", radial(a, 0.76, station + 0.367), radial(a, 0.273, station + 0.112), 0.014)
        if i % 3 == 0:
            plate(
                s,
                "ivory",
                a + 0.271,
                0.841,
                (station + shoulder + 0.518) / 2,
                0.071,
                shoulder - station - 0.789,
                0.044,
                0.013,
            )
            hatch(s, a + 0.505, shoulder - 0.627, 0.24, 0.225, 0.84, "ceramic-white")
    drum(s, "brass", 0.514, shoulder + 0.075, shoulder + 0.256, 96, bevel=0.017)
    ring(s, "steel", 0.505, shoulder + 0.25, 0.024, 88)
    finish(s, "upper-tank-and-separation-band", second)
    return second


def falcon_one(root):
    first = node("first-stage", root)
    early_merlin(node("merlin-1c", first))
    small_tank(first, 12.611)
    early_interstage(first, 0.84, 12.59, 15.121)
    small_upper(root, 15.124, 17.8)
    # 3.5 m aluminium bi-conic fairing, not the later composite ogive.
    profile = [
        (0.752, 17.8),
        (0.76, 17.837),
        (0.76, 19.039),
        (0.758, 19.104),
        (0.537, 20.31),
        (0.517, 20.383),
        (0.182, 21.18),
    ]
    for a in circle(0.409, pi / 2, 16):
        profile.append((0.196 * cos(a), 21.104 + 0.196 * sin(a)))
    payload_shell(root, profile, 0.026)


def falcon_one_e(root):
    from math import acos

    # The plan view in Fig. 1 shows no flown RatSat markings or black interstage.
    finishes.update(
        {
            "satin-tank": ("c6c7c8", 0.7, 0.36),
            "brushed-aluminium": ("b1b6bb", 0.66, 0.32),
            "carbon": ("a9aeb3", 0.56, 0.39),
            "carbon-satin": ("989da1", 0.62, 0.41),
            "ceramic-white": ("ccd0d3", 0.54, 0.35),
            "composite-silver": ("e4e5e6", 0.39, 0.301),
        }
    )
    first = node("first-stage", root)
    motor = node("merlin-1c", first)
    early_merlin(motor)
    s = skin()
    # Inclined outboard supports and mounting collars, Fig. 4, right.
    for a in (pi / 2, 3 * pi / 2):
        for d in (-1, 1):
            bottom = radial(a, 0.224, 1.398, d * 0.105)
            head = radial(a, 0.632, 2.318, d * 0.275)
            rod(s, "steel", bottom, head, 0.036, 16)
            for t in (0.062, 0.095, 0.44, 0.723, 0.77, 0.933):
                rod(
                    s,
                    "titanium",
                    Vector(bottom).lerp(Vector(head), t),
                    Vector(bottom).lerp(Vector(head), t + 0.027),
                    0.046,
                    16,
                )
            rod(s, "engine-alloy", head, radial(a, 0.696, 2.369, d * 0.276), 0.064, 18)
            pipe(
                s,
                "steel",
                [
                    radial(a, 0.163, 0.984, d * 0.1),
                    radial(a, 0.382, 1.26, d * 0.173),
                    radial(a, 0.367, 1.482, d * 0.179),
                    radial(a, 0.601, 2.145, d * 0.289),
                    head,
                ],
                0.014,
                12,
            )
    finish(s, "splayed-mounts", motor)
    small_tank(first, 17.811, extended=True)
    early_interstage(first, 0.84, 17.79, 20.321)
    second = small_upper(root, 20.324, 23.0)
    collar = skin()
    turn(
        collar,
        "satin-tank",
        [
            (0.836, 22.848),
            (0.842, 22.863),
            (0.842, 22.982),
            (0.835, 22.996),
            (0.779, 22.996),
            (0.779, 22.848),
        ],
        160,
    )
    ring(collar, "steel", 0.842, 22.944, 0.005, 144)
    for j in range(48):
        bolt(collar, "titanium", tau * (j + 0.5) / 48, 0.842, 22.904, 0.007, 0.006)
    finish(collar, "composite-base-collar", second)
    # Fig. 5, dimensions in metres. Tangent circular arcs meet a rounded cap.
    R, radius, nose = 4.1, 0.85, 0.18
    end = acos((R - radius) / (R - nose))
    base = 27.4 - nose - (R - nose) * sin(end)
    profile = [(0.839, 23.0), (0.85, 23.05)]
    for a in circle(0, end, 40):
        profile.append((radius - R * (1 - cos(a)), base + R * sin(a)))
    for a in circle(end, pi / 2, 20)[1:]:
        profile.append((nose * cos(a), 27.4 - nose + nose * sin(a)))
    payload_shell(root, profile, 0.028, paint="composite-silver")
