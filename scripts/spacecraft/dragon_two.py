"""Endeavour, 2020. Contoured exterior in Z-up metres, including the four scalloped pods."""

STATIONS = [
    (1.823, 3.6),
    (1.863, 3.69),
    (1.926, 3.753),
    (1.935, 3.798),
    (1.93, 3.888),
    (1.921, 3.942),
    (1.894, 4.14),
    (1.885, 4.32),
    (1.876, 4.5),
    (1.867, 4.68),
    (1.858, 4.86),
    (1.845, 4.995),
    (1.827, 5.13),
    (1.8, 5.229),
    (1.746, 5.4),
    (1.678, 5.571),
    (1.62, 5.715),
    (1.526, 5.94),
    (1.404, 6.21),
    (1.291, 6.48),
    (1.192, 6.75),
    (1.156, 6.84),
    (1.12, 6.92),
]


def swept_profile():
    # Interpolate measured radii with a common first derivative at each
    # station. The narrow joint to the trunk is intentionally sharper.
    result = STATIONS[:5]
    for i in range(5, len(STATIONS) - 1):
        r0, z0 = STATIONS[i - 1]
        r1, z1 = STATIONS[i]
        r2, z2 = STATIONS[i + 1]
        r3, z3 = STATIONS[min(i + 2, len(STATIONS) - 1)]
        a = (r2 - r0) * (z2 - z1) / (z2 - z0)
        b = (r3 - r1) * (z2 - z1) / (z3 - z1)
        for t in circle(0, 1, 6)[:-1]:
            v = t * t * (3 - 2 * t)
            r = r1 * (1 - v) + r2 * v + (a * (1 - t) - b * t) * t * (1 - t)
            result.append((r, z1 + (z2 - z1) * t))
    return result + STATIONS[-1:]


D2_PROFILE = swept_profile()


def ramp(t):
    t = max(0, min(1, t))
    return t * t * (3 - 2 * t)


def finish_capsule(s, name, capsule, **props):
    # Four shoulders are visible looking down the docking axis. Their ridges
    # die out near the cap and the splashdown belt. Keep the wraps registered.
    resupply = capsule.get("resupply")
    resilience = capsule.get("resilience")
    for i, (x, y, z) in enumerate(s["v"]):
        r = sqrt(x * x + y * y)
        u = abs(y) / r
        height = ramp((z - 4.067) / 1.291) * ramp((6.91 - z) / 1.236)
        flare = ramp((u - 0.217) / 0.142) * ramp((0.754 - u) / 0.131)
        if resupply:
            # The CRS-22 side panels have a much longer concave channel
            # under each light cluster, uninterrupted by escape covers.
            height = ramp((z - 3.942) / 1.579) * ramp((6.89 - z) / 1.044)
            # Widen the valley gradually towards the nose. A constant
            # cross-section makes the shoulders wider than the belt below.
            edge = 0.041 + 0.106 * ramp((z - 4.133) / 1.172)
            flare = ramp((u - edge) / 0.194) * ramp((0.719 - u) / 0.202)
            flare -= 0.58 * ramp((0.221 - u) / 0.21) * ramp((z - 4.338) / 0.845)
        elif resilience:
            # C207 seen side-on at the access arm. The centre channel fans
            # out from the belt and narrows under the two optical ports.
            edge = 0.061 + 0.182 * ramp((z - 4.017) / 1.492) - 0.059 * ramp((z - 5.9) / 0.921)
            height = ramp((z - 3.966) / 1.148) * ramp((6.874 - z) / 0.755)
            # Keep the service cover clear at the foot of each scallop.
            flare = ramp((u - edge) / 0.114) * ramp((0.738 - u) / 0.155)
            flare -= 0.46 * ramp((edge + 0.065 - u) / 0.178)
        scale = 1 + 0.139 * flare * height / r
        s["v"][i] = (x * scale, y * scale, z)
    return finish(s, name, capsule, **props)


def pod_depth(u, z):
    # Each paired cover sits inside a bell-shaped recess. The narrow return
    # at the top of the eyebrow casts the long curved shadow on the pad.
    x = abs(u - 1.064) * 1.835
    # Smoothly round the two upper corners of the recess into the sides.
    up = 5.205 - z
    side = 0.258 + 0.346 * up - x
    crease = 0.5 * (side + up - sqrt((side - up) ** 2 + 0.021))
    mouth = ramp((crease + 0.088) / 0.146)
    return 0.214 * mouth * ramp((z - 3.942) / 1.061) * ramp((u - 0.714) / 0.052)


def escape_fairings(capsule, crew):
    cover = skin()
    plugs = skin() if capsule.get("abortTest") else None
    for c in (0, pi):
        for d in (-1, 1):

            def skin_point(u, z, lip=0):
                depth = pod_depth(u, z) if crew else 0
                return radial(c + d * u, radius_at(D2_PROFILE, z) - depth + lip, z)

            if plugs is not None:
                # End the ceramic at the rectangular boundary around each
                # pair. The aperture loft below continues all the way inside.
                for x0, x1, n in (
                    (0.714, 0.928, 24),
                    (0.928, 1.064, 18),
                    (1.064, 1.2, 18),
                    (1.2, pi / 2, 40),
                ):
                    for z0, z1, m in ((3.942, 4.879, 58), (4.879, 5.099, 18), (5.099, 5.439, 24)):
                        if 0.928 <= x0 < 1.2 and z0 == 4.879:
                            aperture(cover, c, d, z0, z1, (x0 + x1) / 2, 4.989, 0.102, 0.071, 0, plugs=plugs)
                            continue
                        rows = [[skin_point(u, z) for u in circle(x0, x1, n)][::d] for z in circle(z0, z1, m)]
                        loft(cover, "ceramic-white", rows, False)
            else:
                rows = []
                for z in circle(3.942, 5.439, 99):
                    rows.append([skin_point(u, z) for u in circle(0.714, pi / 2, 92)][::d])
                loft(cover, "ceramic-white", rows, False)
            if crew and plugs is None:
                for q in (-1, 1):
                    path = [
                        skin_point(1.064 + q * 0.068 + 0.058 * cos(t), 4.989 + 0.071 * sin(t), 0.002)
                        for t in circle(0, tau, 40)
                    ]
                    tube(cover, "ivory", path, 0.004, 6)
            if crew:
                path = []
                for q in (-1, 1):
                    path.extend(
                        [
                            skin_point(1.064 + q * (0.356 + 0.049 * (4.89 - z)), z, 0.003)
                            for z in circle(3.968, 4.899, 27)[::(-q)]
                        ]
                    )
                    if q < 0:
                        path.extend(
                            [
                                skin_point(1.064 - 0.355 * cos(t), 4.899 + 0.493 * sin(t), 0.003)
                                for t in circle(0, pi, 48)
                            ]
                        )
                tube(cover, "ivory", path, 0.0034, 6)
    if plugs is not None:
        finish_capsule(plugs, "escape-covers", capsule, coverCount=8)
    finish_capsule(cover, "escape-fairings" if crew else "cargo-side-cheeks", capsule)


def aperture(s, a, d, bottom, top, u, z, w, h, tilt, glass=False, plugs=None):
    # Sample the ceramic down to a swept ellipse. The first loop is
    # rectangular to join its neighbours. No unbroken skin crosses the port.
    points = []
    for i in range(4):
        for j in range(18):
            v = 2 * j / 18 - 1
            x, y = [(1, v), (-v, 1), (-1, -v), (v, -1)][i]
            t = (i + j / 18) * pi / 2 - pi / 4
            dx = (w * cos(t) * cos(tilt) - h * sin(t) * sin(tilt)) / radius_at(D2_PROFILE, z)
            dz = w * cos(t) * sin(tilt) + h * sin(t) * cos(tilt)
            edge = u + 0.068 * x if plugs is not None else 0.531 + 0.183 * x
            points.append((edge, (bottom + top + (top - bottom) * y) * 0.5, dx, dz))

    def rim(f, size=1, depth=0, drift=0):
        row = []
        for x0, z0, dx, dz in points[::d]:
            q = x0 * (1 - f) + f * (u + size * dx + drift)
            v = z0 * (1 - f) + f * (z + size * dz)
            inset = pod_depth(q, v) if plugs is not None else 0
            row.append(radial(a + d * q, radius_at(D2_PROFILE, v) + depth - inset, v))
        return row

    loft(s, "ceramic-white", [rim(t) for t in circle(0, 1, 4 if plugs is not None else 11)])
    if plugs is not None:
        loft(plugs, "ceramic-white", [rim(1, 0.951, 0.005), rim(1, 0.591, 0.007), rim(1, 0, 0.009)[:1]])
    last = rim(1)
    for k, f, r in (
        ("ivory", 0.986, 0.003),
        ("brushed-aluminium", 0.937, 0.004),
        ("seal", 0.91, -0.001),
        ("carbon-satin", 0.866, -0.019),
    ):
        row = rim(1, f, r)
        loft(s, k, [last, row])
        last = row
    if glass:
        loft(
            s,
            "optical-port",
            [
                last,
                rim(1, 0.731, -0.016),
                rim(1, 0.458, -0.012),
                [radial(a + d * u, radius_at(D2_PROFILE, z) - 0.009, z)],
            ],
        )
        return
    for k, f, depth in (
        ("engine-alloy", 0.762, -0.048),
        ("heat", 0.692, -0.084),
        ("carbon-satin", 0.491, -0.135),
        ("ceramic-black", 0.316, -0.216),
    ):
        row = rim(1, f, depth, depth * 0.072)
        loft(s, k, [last, row])
        last = row
    inset = pod_depth(u, z) if plugs is not None else 0
    loft(s, "shadow", [last, [radial(a + d * u, radius_at(D2_PROFILE, z) - 0.244 - inset, z)]])


def d2_hull(capsule, crew):
    s = skin()
    turn(s, "ivory", D2_PROFILE[:6], 240)
    for z, h in [(3.692, 0.008), (3.803, 0.005), (3.939, 0.009), (6.621, 0.003)]:
        ring(s, "latch-alloy" if z < 3.9 else "ivory", radius_at(D2_PROFILE, z), z, h, 208, 6)
    for i in range(28):
        a = i * tau / 28
        tube(s, "seam", [radial(a, r, z) for r, z in D2_PROFILE[1:6]], 0.0035, 6)
    turn(
        s,
        "ceramic-white",
        [(radius_at(D2_PROFILE, 6.324), 6.324)] + [(r, z) for r, z in D2_PROFILE if z > 6.324],
        248,
    )
    turn(s, "seal", [(1.12, 6.919), (1.12, 6.939)], 212)
    glass = skin()
    for a in (0, pi):
        for d in (-1, 1):

            def panel(u1, u2, z1, z2, sections=18):
                loft(
                    s,
                    "ceramic-white",
                    [
                        [radial(a + d * u, radius_at(D2_PROFILE, z), z) for u in circle(u1, u2, sections)][
                            ::d
                        ]
                        for z in circle(z1, z2, 18)
                    ],
                    False,
                )

            panel(0, 0.348, 3.942, 4.483)
            panel(0.348, 0.714, 3.942, 4.483)
            for bottom, top, u, z, w, h, tilt in [
                (4.483, 4.864, 0.579, 4.676, 0.076, 0.148, 0.302),
                (4.864, 5.103, 0.501, 4.987, 0.111, 0.067, -0.722),
                (5.103, 5.439, 0.49, 5.244, 0.155, 0.074, 0.565),
            ]:
                panel(0, 0.348, bottom, top)
                aperture(s, a, d, bottom, top, u, z, w, h, tilt)
            panel(0, 0.348, 5.439, 6.324)
            if a == 0 and crew:
                aperture(glass, 0, d, 5.439, 6.324, 0.551, 5.847, 0.156, 0.271, 0.019, True)
            else:
                panel(0.348, 0.714, 5.439, 6.324)
            panel(0.714, pi / 2, 5.439, 6.324, 48)
    finish_capsule(s, "capsule-skin", capsule, draco=12, escapePairs=4 if crew else 0)
    if crew:
        finish_capsule(glass, "viewports", capsule, panes=2)
    escape_fairings(capsule, crew)


def meatball(ink, a, r, z):
    decal(
        ink, "early-blue", a, r, z, [(0.144 * cos(t), 0.132 * sin(t)) for t in circle(0, tau, 52)[:-1]], True
    )
    for i in range(37):
        x = 0.123 * cos(i * 7.17) * cos(i * 3.71)
        y = 0.112 * sin(i * 7.17) * cos(i * 3.71)
        decal(
            ink, "enamel", a, r + 0.003, z, [(x - 0.002, y), (x, y + 0.002), (x + 0.002, y), (x, y - 0.002)]
        )
    decal(
        ink,
        "red",
        a,
        r + 0.004,
        z,
        [(-0.163, -0.044), (0.084, 0.019), (0.173, 0.068), (0.083, 0.008), (0.018, -0.124), (0.051, -0.021)],
    )
    tube(
        ink,
        "ivory",
        [
            radial(a + 0.042 * cos(t) + 0.014 * sin(t), r + 0.006, z - 0.065 * cos(t) + 0.027 * sin(t))
            for t in circle(0, tau, 60)
        ],
        0.0014,
        6,
    )
    capsule_stencil(ink, r + 0.008, a, z, "NASA", 0.044, 0.043, 0.053, "enamel")


def dragon_badge(ink, a):
    decal(
        ink,
        "carbon",
        a,
        1.522,
        4.233,
        [
            (-0.171, 0.119),
            (-0.057, 0.081),
            (0.072, 0.04),
            (0.111, 0.006),
            (0.156, -0.002),
            (0.169, -0.044),
            (0.124, -0.029),
            (0.052, -0.033),
            (-0.037, -0.053),
            (-0.043, -0.037),
            (-0.124, -0.028),
            (-0.099, -0.012),
            (-0.112, 0.037),
            (-0.155, 0.082),
            (-0.069, 0.054),
        ],
    )
    decal(ink, "ceramic-white", a, 1.525, 4.242, [(-0.065, 0.057), (0.047, 0.009), (0.048, -0.002)])
    capsule_stencil(ink, 1.522, a, 4.119, "DRAGON", 0.048, 0.049, 0.072, "carbon")


def d2_markings(capsule, crew=True, abort=False):
    ink = skin()
    for a in (0, pi):
        flag(ink, a - 1.058, 1.508, 5.754, 0.451)
        meatball(ink, a + 1.058, 1.507, 5.754)
    if not abort:
        spacex(ink, 0, 1.509, 6.658, 0.194, False, "navy", "ceramic-white")
        dragon_badge(ink, 0)
    ink["v"] = [
        (x * k, y * k, z)
        for x, y, z in ink["v"]
        for k in [1 + (radius_at(D2_PROFILE, z) - 1.5) / sqrt(x * x + y * y)]
    ]
    name = "c205-markings" if abort else "endeavour-markings" if crew else "cargo-markings"
    finish_capsule(ink, name, capsule)


def panel_line(s, key, a, outline, r, width):
    # Resample straight runs including the closing edge. Long chords
    # would otherwise disappear beneath the curved ceramic.
    path = []
    for i, (u, v) in enumerate(outline):
        x, z = outline[(i + 1) % len(outline)]
        n = 1 + int((abs(x - u) * 1.85 + abs(z - v)) / 0.038)
        for t in circle(0, 1, n)[:-1]:
            h = v + (z - v) * t
            path.append(radial(a + u + (x - u) * t, radius_at(D2_PROFILE, h) + r, h))
    tube(s, key, path + path[:1], width, 7)


def d2_doors(capsule, crew=True):
    s = skin()
    # Perimeter gaps and white ceramic plugs along each panel.
    for a, z, w, h, b in [(0, 5.812, 0.971, 1.09, 0.194), (0, 4.627, 1.102, 1.141, 0.139)]:
        for v, key, r in ((0, "seam", 0.006), (0.014, "ivory", 0.003)):
            panel_line(
                s,
                key,
                a,
                [(x / radius_at(D2_PROFILE, z), z + y) for x, y in round_loop(w + v, h + v, b)],
                0.003,
                r,
            )
        for i in range(16):
            q = (i - 7.5) * 0.045
            for d in (-1, 1):
                k = z + d * (h * 0.5 + 0.044)
                bolt(s, "ivory", a + q, radius_at(D2_PROFILE, k) - 0.008, k, 0.009, 0.013, n=9)
    capsule_lid(s, D2_PROFILE, 0.174, 5.828, 0.197, 0.174, 0.04, "ivory", "ceramic-white", 0.003)
    if crew:
        for d in (-1, 1):
            for i in range(21):
                t = tau * i / 21
                a = d * (0.551 + 0.123 * cos(t))
                z = 5.847 + 0.307 * sin(t)
                bolt(s, "ivory", a, radius_at(D2_PROFILE, z) - 0.009, z, 0.011, 0.014, n=12)
    # Ceramic fasteners and removable cheek panels over each pod pair.
    for c in (0, pi):
        for d in (-1, 1):
            for i in range(16):
                z = 5.371 + 0.072 * i
                u = 1.277 - 0.011 * (z - 5.371)
                bolt(s, "ivory", c + d * u, radius_at(D2_PROFILE, z) - 0.006, z, 0.008, 0.012, n=10)
            for dz in (5.374, 6.464):
                for j in range(14):
                    u = 0.85 + 0.031 * j
                    bolt(s, "ivory", c + d * u, radius_at(D2_PROFILE, dz) - 0.006, dz, 0.008, 0.012, n=10)
    for a in (pi / 2, -pi / 2):
        for d in (-1, 1):
            t = a + 0.164 * d
            for key, r, f in [
                ("latch-alloy", 0.091, 0.01),
                ("carbon", 0.081, 0.013),
                ("optical-port", 0.067, 0.016),
            ]:
                span = 2.34 if capsule.get("resilience") else 2
                wrap_patch(s, key, D2_PROFILE, t, 6.692, 2 * r, span * r, r, f)
        bolt(s, "early-blue" if a > 0 else "red", a, 1.205, 6.713, 0.023, 0.021, n=20)
        for r, z in STATIONS[4:15]:
            bolt(s, "ivory", a, r - 0.005, z, 0.012, 0.009, n=10)
    for d in (-1, 1):
        t = pi + d * 0.723
        capsule_lid(s, D2_PROFILE, t, 5.481, 0.179, 0.156, 0.039, "ivory", "ceramic-white")
    capsule_lid(s, D2_PROFILE, pi, 6.749, 0.299, 0.187, 0.068, "seam", "ceramic-white")
    for a in (0, pi):
        for d in (-1, 1):
            # Outline of the removable, three-lobed Draco service panel.
            outline = [
                (0.397, 5.305),
                (0.474, 5.411),
                (0.551, 5.38),
                (0.601, 5.268),
                (0.675, 4.71),
                (0.641, 4.512),
                (0.541, 4.445),
                (0.518, 4.601),
                (0.51, 4.769),
                (0.484, 4.816),
                (0.438, 4.824),
                (0.382, 4.947),
                (0.426, 5.084),
                (0.386, 5.207),
                (0.397, 5.305),
            ]
            # Subdivide the outline twice to soften the tangent between the lobes.
            path = outline[:-1]
            for j in range(2):
                path = [
                    (0.75 * p[0] + 0.25 * q[0], 0.75 * p[1] + 0.25 * q[1])
                    for i, x in enumerate(path)
                    for y in [path[(i + 1) % len(path)]]
                    for p, q in [(x, y), (y, x)]
                ]
            panel_line(s, "seam", a, [(d * u, z) for u, z in path], 0.0028, 0.0041)
    finish_capsule(s, "thermal-doors-and-navigation", capsule)
    s = skin()
    a = 0.418
    plate(s, "latch-alloy", a, 1.902, 4.17, 0.233, 0.413, 0.104, 0.022)
    plate(s, "ivory", a, 1.957, 4.17, 0.214, 0.398, 0.018, 0.008)
    for i in range(6):
        for x in (-0.067, 0.067):
            z = 4.028 + i * 0.056
            bolt(s, "steel", a, 1.964, z, 0.019, 0.009, x, 20)
            bolt(s, "seal", a, 1.972, z, 0.009, 0.003, x, 12)
    plate(s, "ceramic-white", a, 1.971, 4.163, 0.254, 0.443, 0.177, 0.042)
    plate(s, "ivory", a, 2.06, 4.164, 0.207, 0.399, 0.009, 0.004)
    finish_capsule(s, "service-cover", capsule)


def demo_two(root):
    d2_trunk(root)
    capsule = node("dragon-capsule", root)
    d2_hull(capsule, True)
    d2_doors(capsule)
    d2_markings(capsule)
    d2_docking(capsule)
