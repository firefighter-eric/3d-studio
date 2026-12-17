"""Falcon Block 5. Reference stations measured from the first-stage nozzle plane."""


def hatch(s, a, z, w, h, radius=1.85, paint="ivory"):
    # Flush curved panel with separate perimeter seal, fasteners and latch.
    for key, dr, inset in (("seal", 0.003, 0), (paint, 0.008, 0.018)):
        span = (w / 2 - inset) / radius
        band(s, key, radius + dr, z, h - 2 * inset, 12, (a - span, a + span))
    for sign in (-1, 1):
        for y in (-0.39, 0, 0.39):
            bolt(
                s, "titanium", a + sign * (w * 0.5 - 0.045) / radius, radius + 0.007, z + h * y, 0.011, 0.007
            )
    plate(s, "seam", a, radius + 0.013, z, w * 0.28, 0.036, 0.012)


def landing(parent, i, a, heavy=False):
    leg = node(
        "landing-leg-" + str(i), parent, radial(a, 1.84, 3.4), a, articulation="landing-leg", azimuth=a
    )
    s = skin()
    if heavy:
        # Leave clearance between adjacent folded hinge barrels on the three-core stack.
        leg.scale.x = 0.81
    # Twin convex cheeks fold onto a cylindrical tank. The top is a rounded shoe.
    sections = [
        (-0.43, 0.85, 0.19),
        (-0.31, 0.96, 0.29),
        (0.1, 0.97, 0.355),
        (1.7, 0.86, 0.408),
        (3.5, 0.719, 0.418),
        (5.38, 0.57, 0.385),
        (6.57, 0.48, 0.365),
        (7.1, 0.392, 0.353),
        (7.39, 0.32, 0.33),
        (7.57, 0.21, 0.314),
        (7.63, 0.115, 0.30),
    ]
    rows = []
    for z, w, d in sections:

        def point(x, q):
            u = w * x
            return (u, 1.84 - sqrt(1.87**2 - u * u) - q, z)

        rows.append(
            [point(x, d * (0.59 + 0.41 * (1 - x * x))) for x in circle(-1, 1, 24)]
            + [point(1, 0.046)]
            + [point(x, 0.035) for x in circle(1, -1, 18)]
            + [point(-1, 0.046)]
        )
    loft(s, "carbon", rows, caps=True)
    for side in (-1, 1):
        line = [
            (side * w * 0.91, 1.84 - sqrt(1.87**2 - (w * 0.91) ** 2) - 0.68 * d, z) for z, w, d in sections
        ]
        tube(s, "carbon-satin", line, 0.027)
        tube(s, "ceramic-black", [(x * 0.68, y + 0.128, z) for x, y, z in line], 0.055)
        box(s, "carbon-satin", (side * 0.72, -0.112, 0), (0.24, 0.32, 0.64), bevel=0.058)
        rod(s, "titanium", (side * 0.55, -0.185, 0), (side * 0.97, -0.185, 0), 0.135, 24)
        rod(s, "seal", (side * 0.97, -0.185, 0), (side * 0.983, -0.185, 0), 0.098, 20)
        rod(s, "steel", (side * 0.983, -0.185, 0), (side * 0.993, -0.185, 0), 0.052, 6)
        for z, w, d in sections[2:9]:
            x = side * w * 0.84
            y = 1.84 - sqrt(1.87**2 - x * x) - d * 0.745
            rod(s, "titanium", (x, y + 0.021, z), (x, y - 0.012, z), 0.014, 8)
    tube(s, "carbon-satin", [(0, -0.031 - d, z) for z, w, d in sections], 0.035, 12)
    box(s, "carbon-satin", (0, -0.24, 7.48), (0.48, 0.29, 0.31), bevel=0.11)
    box(s, "ceramic-black", (0, -0.28, 7.63), (0.36, 0.27, 0.22), bevel=0.078)
    if heavy:
        # The deployed shoe is horizontal at the film's 2.22 radian stop.
        stop = 2.22
        for height, thickness, width, paint in (
            (0.088, 0.10, 0.60, "carbon-satin"),
            (0.019, 0.038, 0.56, "ceramic-black"),
        ):
            box(
                s,
                paint,
                (0, -0.415 + height * sin(stop), 7.74 + height * cos(stop)),
                (width, 0.39, thickness),
                bevel=0.015,
                tilt=pi - stop,
            )
    finish(s, "folded-carbon-shell", leg)
    brace = node("leg-brace-" + str(i), parent, radial(a, 2.02, 7.5), a, articulation="leg-brace", azimuth=a)
    brace.scale.z = 2.1
    s = skin()
    for z1, z2, r, finish_name in [
        (0, 0.48, 0.092, "titanium"),
        (0.46, 0.74, 0.072, "steel"),
        (0.72, 1, 0.055, "rim"),
    ]:
        drum(s, finish_name, r, z1, z2, 20, bevel=0.007)
        ring(s, "seal", r, z2 - 0.02, 0.008, 20, 6)
    finish(s, "telescoping-strut", brace)


def grid(parent, i, a, z):
    pivot = node("grid-fin-" + str(i), parent, radial(a, 1.992, z), a, articulation="grid-fin", azimuth=a)
    s = skin()
    rod(s, "titanium", (-0.38, 0, 0), (0.38, 0, 0), 0.097, 28)
    for side in (-1, 1):
        rod(s, "seal", (side * 0.28, 0, 0), (side * 0.4, 0, 0), 0.125, 24)
        rod(s, "steel", (side * 0.402, 0, 0), (side * 0.417, 0, 0), 0.07, 6)
        rod(s, "titanium", (side * 0.14, 0, 0), (side * 0.44, 0, 0.34), 0.067, 14)
        box(s, "engine-alloy", (side * 0.644, 0, 1.1), (0.065, 0.232, 1.564), bevel=0.026)
    for h in (0.34, 1.86):
        box(s, "titanium", (0, 0, h), (1.298, 0.244, 0.066), bevel=0.023)
    # Two sets of thin, interleaved cast vanes, clipped to the frame.
    for direction in (-1, 1):
        for j in range(-9, 10):
            k = j * 0.142
            u = max(-0.632, -0.75 - k)
            v = min(0.632, 0.75 - k)
            if u >= v:
                continue
            p, q = (direction * u, k + u + 1.1), (direction * v, k + v + 1.1)
            dx, dz = direction * 0.009, -0.009
            row = [
                (x + dx * m, t + dz * m)
                for x, t, m in [(p[0], p[1], 1), (q[0], q[1], 1), (q[0], q[1], -1), (p[0], p[1], -1)]
            ]
            if direction > 0:
                row.reverse()
            loft(
                s, "titanium", [[(x, y, z) for x, z in row] for y in (-0.105, 0.105)], smooth=False, caps=True
            )
    finish(s, "open-diamond-casting", pivot)


def octaweb(parent):
    s = skin()
    drum(s, "ceramic-black", 1.79, 1.78, 1.9, 96)
    for r in (1.67, 1.72, 1.76):
        ring(s, "titanium", r, 1.51, 0.022, 96, 6)
    for i in range(8):
        a = (i + 0.5) * tau / 8
        for z in (1.38, 1.73):
            rod(s, "titanium", radial(a, 0.54, z), radial(a, 1.8, z), 0.044, 8)
        plate(s, "engine-alloy", a, 1.15, 1.55, 0.06, 0.32, 1.22)
        rod(s, "steel", radial(a, 0.61, 1.38), radial(a, 1.62, 1.72), 0.032)
        rod(s, "engine-alloy", radial(a, 0.52, 1.48), radial(a + pi / 4, 0.52, 1.48), 0.063)
    layout = [(origin, 0)] + [(radial(a, 1.197, 0), a) for a in circle(0, tau, 8)[:-1]]
    for loc, a in layout:
        ring(s, "steel", 0.399, 1.713, 0.043, 40, 8, loc)
        for j in range(8):
            x, y, z = radial(j * pi / 4, 0.332, 1.71)
            drum(s, "brass", 0.022, 1.675, 1.74, 6, (loc[0] + x, loc[1] + y, 0))
    for i in range(48):
        a = i * tau / 48
        plate(s, "carbon-satin", a, 1.809, 2.5, 0.045, 1.83, 0.068, 0.01)
        for z in (1.6, 3.23):
            bolt(s, "titanium", a, 1.841, z, 0.021, 0.009)
    finish(s, "octaweb", parent)
    motors(parent, "merlin-1d", layout)


def booster(parent, side=False, heavy=False):
    first = node("first-stage", parent)
    s = skin()
    drum(s, "ceramic-white", 1.85, 3.83, 40.68, 192, bevel=0.025)
    turn(
        s,
        "carbon",
        [
            (1.72, 1.82),
            (1.72, 1.34),
            (1.78, 1.31),
            (1.819, 1.35),
            (1.825, 3.49),
            (1.851, 3.78),
            (1.851, 3.853),
        ],
        160,
    )
    band(s, "carbon-satin", 1.854, 3.84, 0.043)
    for z in (4.1, 5.79, 13.27, 16.85, 24.03, 27.62, 31.21, 34.8, 38.39, 40.55):
        band(s, "ivory", 1.852, z, 0.014, 192)
    # Separate casing and castellated lip leave a real open interstage around MVac.
    end = 42.64 if side else 47.38
    turn(
        s,
        "enamel" if side else "carbon",
        [
            (1.855, 40.644),
            (1.855, end - 0.018),
            (1.844, end),
            (1.79, end),
            (1.785, end - 0.018),
            (1.785, 40.67),
        ],
        192,
    )
    turn(s, "ivory", [(0, 41.84), (0.58, 41.8), (1.17, 41.57), (1.52, 41.19), (1.774, 40.7)][::-1], 112)
    ring(s, "carbon-satin", 1.85, 40.66, 0.033, 144)
    band(s, "ivory" if side else "carbon-satin", 1.857, end - 0.094, 0.18, 160)
    for i in range(24):
        a = tau * i / 24
        plate(s, "ceramic-black", a, 1.776, (end + 40.75) / 2, 0.05, end - 40.84, 0.04)
        if not side:
            plate(s, "carbon-satin", a, 1.858, end - 0.19, 0.061, 0.34, 0.026, 0.009)
            bolt(s, "titanium", a, 1.86, end - 0.069, 0.019, 0.023)
    spines = (0, pi) if side else (pi * 0.5, pi * 1.5)
    for a in spines:
        # Conduit spine and scalloped run-outs over the tank.
        rows = []
        for z, w, d in (
            (3.6, 0.19, 0.09),
            (4.1, 0.22, 0.18),
            (12, 0.164, 0.173),
            (12.56, 0.128, 0.141),
            (37.28, 0.128, 0.141),
            (38.1, 0.216, 0.204),
            (40.63, 0.216, 0.204),
            (41.45, 0.108, 0.038),
        ):
            rows.append(
                [
                    radial(a, 1.835 + d * v, z, w * u)
                    for u, v in [(-1, 0), (-1, 0.68), (-0.68, 1), (0.68, 1), (1, 0.68), (1, 0)]
                ]
            )
        loft(s, "carbon", rows, caps=True)
        for z in circle(4.45, 40.25, 19):
            plate(s, "carbon-satin", a, 1.943, z, 0.32, 0.036, 0.216, 0.009)
        for z in (15.94, 37.77):
            plate(s, "carbon", a, 1.889, z, 0.446, 1.48, 0.178, 0.072, -0.19)
        for z in (13.91, 33.8, 39.6):
            hatch(s, a + 0.43, z, 0.38, 0.47, paint="ceramic-white")
    for i in range(4):
        a = pi / 4 + i * pi / 2
        plate(s, "carbon", a, 1.887, 40.69, 0.47, 0.86, 0.201, 0.062)
        plate(s, "carbon-satin", a, 1.884, 3.42, 1.01, 0.89, 0.24, 0.085)
        grid(first, i + 1, a, 40.88 if not side else 40.5)
        landing(first, i + 1, a, heavy)
    finish(s, "block-5-tanks-and-skirt", first)
    ink = skin()
    for a in (parent["side"] * pi / 2,) if side else (0, pi):
        spacex(ink, a, 1.857, 25.01, 1.168)
        if side:
            continue
        flag(ink, a, 1.858, 36.72, 1.97)
        # Red swept crest above the small flight-family stencil.
        decal(
            ink,
            "red",
            a,
            1.859,
            38.57,
            [(-0.84, 0.87), (-0.3, 0.4), (0.04, 0.29), (0.82, 0.27), (0.02, 0.14), (-0.48, 0.33)],
        )
        for k, ch in enumerate("FH" if heavy else "F9"):
            for j, stroke in enumerate(glyphs[ch]):
                decal(
                    ink,
                    "ceramic-white" if j else "carbon",
                    a,
                    1.859 + 0.002 * j,
                    38.12,
                    [((x - 1.11 + k * 1.22) * 0.308, y * 0.367) for x, y in stroke],
                )
        for k in range(14):
            for j in range(5):
                if (k + j) % 2:
                    za = a + 0.84 + 0.033 * k
                    band(ink, "carbon", 1.857, 40.578 - j * 0.062, 0.061, 2, (za - 0.0165, za + 0.0165))
    finish(ink, "conformal-flight-markings", first)
    octaweb(first)
    return first


def payload_shell(parent, profile, thickness, split=0, paint="enamel", locks=18):
    """Split at X=0. Skin normals and circumferential stiffeners face the open side too."""
    for i, part in enumerate(("left", "right")):
        s = skin()
        arc = (split + i * pi + 0.002, split + (i + 1) * pi - 0.002)
        inner = [(max(0.001, r - thickness), z) for r, z in profile[:-1]] + [(0, profile[-1][1])]
        turn(s, paint, profile, 112, arc=arc)
        turn(s, "ivory", inner[::-1], 96, arc=arc)
        turn(s, "titanium", [inner[0], profile[0]], 96, arc=arc)
        # A rib cut on an inclined surface needs clearance above the separation rim.
        r0, z0 = profile[0]
        r1, z1 = profile[1]
        dz = thickness * 0.58
        rib_path = [(r0 + dz * (r1 - r0) / (z1 - z0), z0 + dz)] + [
            point for point in profile[1:-4] if point[1] < profile[-1][1] - thickness * 0.66
        ]
        for a, sign in zip(arc, (1, -1)):
            tube(
                s,
                "seam",
                [radial(a, r - thickness * 0.52, z, sign * thickness * 0.51) for r, z in rib_path],
                thickness * 0.48,
                8,
            )
        lo = profile[0][1]
        top = profile[-1][1]
        for j in range(1, 13):
            z = lo + (top - lo) * j / 14
            for (r1, z1), (r2, z2) in zip(inner, inner[1:]):
                if z1 <= z < z2:
                    rad = r1 + (z - z1) / (z2 - z1) * (r2 - r1)
                    ring(s, "ivory", rad, z, thickness * 0.65, 72, 6, arc=arc)
                    break
        for j in range(12):
            a = arc[0] + (j + 0.5) * pi / 12
            tube(s, "ivory", [radial(a, r - thickness, z) for r, z in rib_path], thickness * 0.52, 6)
        scale = (top - lo) / 13.1
        for a in (arc[0] + 0.023, arc[1] - 0.023):
            for j in range(locks):
                z = lo + scale * (0.18 + j * (0.67 * 17 / (locks - 1)))
                for (r1, z1), (r2, z2) in zip(profile, profile[1:]):
                    if z1 <= z < z2:
                        r = r1 + (z - z1) / (z2 - z1) * (r2 - r1)
                        plate(s, "ivory", a, r, z, 0.06 * scale, 0.14 * scale, 0.038 * scale, 0.008 * scale)
                        bolt(s, "titanium", a, r + 0.018 * scale, z, 0.013 * scale, 0.006 * scale)
                        break
        finish(s, "fairing-" + part, parent, seamStations=locks)


def upper_stage(parent, offset=0, radius=1.85, locks=18):
    upper = node("second-stage", parent, (0, 0, offset))
    upper.scale.x = upper.scale.y = radius / 1.85
    s = skin()
    turn(s, "ivory", [(0.43, 47.16), (0.87, 47.235), (1.38, 47.42), (1.83, 47.7)], 144)
    drum(s, "ceramic-white", 1.85, 47.395, 56.83, 192, bevel=0.03)
    for z in (47.44, 47.79, 48.24, 51.1, 54.36, 56.64):
        band(s, "ivory", 1.853, z, 0.022, 192)
    drum(s, "steel", 1.85, 56.818, 56.918, 160, bevel=0.019)
    turn(s, "ivory", [(1.8, 56.903), (1.55, 57.14), (1.206, 57.37), (0.36, 57.47), (0, 57.47)], 128)
    drum(s, "titanium", 1.31, 57.452, 57.57, 96, bevel=0.02)
    turn(s, "carbon-satin", [(1.26, 57.57), (0.812, 58.22), (0.766, 58.22), (1.21, 57.57)], 96)
    ring(s, "steel", 0.8, 58.22, 0.036, 96)
    for i in range(12):
        a = i * tau / 12
        rod(s, "titanium", radial(a, 0.52, 47.19), radial(a, 1.8, 47.42), 0.031)
        bolt(s, "steel", a, 1.854, 47.53, 0.021, 0.015)
        if i % 3 == 1:
            plate(s, "ivory", a, 1.889, 52.16, 0.111, 8.84, 0.12, 0.029)
            plate(s, "enamel", a, 1.891, 48.04, 0.28, 0.32, 0.177, 0.05)
            hatch(s, a - 0.41, 55.32, 0.36, 0.45, paint="ceramic-white")
    finish(s, "upper-tank-and-payload-adapter", upper)
    merlin(node("merlin-vacuum", upper, (0, 0, 43.78)), vacuum=True)
    # 13.1 m standard fairing. Tangent shoulder, constant barrel, rounded ogive.
    profile = [
        (radius, 56.9),
        (radius + 0.039, 56.95),
        (2.571, 58.12),
        (2.595, 58.176),
        (2.6, 58.238),
        (2.6, 64.85),
    ]
    for t in circle(0, pi / 2, 48)[1:]:
        profile.append((2.6 * cos(t) * (1 - 0.21 * sin(t) ** 2), 64.85 + 5.15 * sin(t)))
    payload_shell(parent, profile, 0.058, locks=locks)
    # Keep the service ports attached to each petal during inspection.
    for obj in parent.children:
        if obj["part"].startswith("fairing-"):
            obj.location.z = offset
            ports = skin()
            sign = 1 if obj["part"] == "fairing-left" else -1
            for a in (0.41 * sign, pi - 0.41 * sign):
                hatch(ports, a, 59.44, 0.18, 0.22, 2.6, "enamel")
                bolt(ports, "seam", a, 2.6, 59.15, 0.03, 0.016)
            finish(ports, "service-ports", obj)


def falcon9(root):
    booster(root)
    upper_stage(root)
