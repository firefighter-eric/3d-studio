"""COTS Demo 1 returned capsule, in the condition displayed at Hawthorne.
The meridian through the framed round window faces -Y. No trunk or CBM.
"""

from math import atan2

finishes.update(
    {
        "c1-cloth": ("ffffff", 0.076, 0.556),
        "c1-pica": ("ffffff", 0.074, 0.761),
        "c1-flax": ("cdc1ab", 0.195, 0.449),
        "c1-felt": ("756154", 0.18, 0.593),
        "c1-scar": ("473735", 0.304, 0.473),
        "c1-ink": ("235e99", 0.173, 0.384),
        "c1-brass": ("9a7961", 0.694, 0.32),
        "c1-seal": ("1e1919", 0.254, 0.573),
        "c1-dark": ("383635", 0.26, 0.52),
        "c1-mica": ("618b9e", 0.626, 0.13),
        "c1-collar": ("e2daca", 0.088, 0.414),
    }
)
C1 = [
    (1.812, 0.45),
    (1.819, 0.477),
    (1.821, 0.493),
    (1.818, 0.563),
    (1.567, 1.359),
    (1.561, 1.383),
    (1.55, 1.409),
    (1.165, 2.776),
    (1.144, 2.826),
    (1.114, 2.878),
    (1.064, 2.925),
    (1.037, 2.944),
]


def c1r(z):
    return radius_at(C1, z)


def c1_surface(obj, shield=False):
    # Unwrap the shoulder of the shield beyond the flat polar disc. Resolve
    # the longitude wrap per polygon instead of stretching the last column.
    mesh = obj.data
    coords = []
    for p in mesh.vertices:
        x, y, z = p.co
        if shield:
            f = (1 + max(0, z - 0.146) / 1.889) / 4.52
            coords.append((0.5 + x * f, 0.5 + y * f))
        else:
            coords.append((0.5 + atan2(x, -y) / tau, z / 3.2))
    uv = []
    for face1 in mesh.polygons:
        points = [coords[i] for i in face1.vertices]
        across = not shield and max(p[0] for p in points) - min(p[0] for p in points) > 0.5
        for u, v in points:
            uv.extend((u + 1 if across and u < 0.5 else u, v))
    mesh.uv_layers.new(name="Flow").data.foreach_set("uv", uv)


def c1_ablator(root, small):
    # PICA-X tiles from the crown to the rounded shoulder. The valleys are
    # geometry, extending down the sides where they cross the burnt perimeter.
    shield = skin()
    seam = skin()
    courses = [
        (1, 0, [(0, 0), (0.051, 0.0003), (0.143, 0.0012), (0.246, 0.0034), (0.367, 0.0062)]),
        (6, 0, [(0.367, 0.0062), (0.49, 0.0102), (0.601, 0.015), (0.74, 0.021)]),
        (12, 0, [(0.74, 0.021), (0.945, 0.033), (1.104, 0.045), (1.274, 0.061), (1.4, 0.076)]),
        (
            24,
            0,
            [
                (1.4, 0.076),
                (1.53, 0.095),
                (1.634, 0.111),
                (1.69, 0.129),
                (1.735, 0.161),
                (1.772, 0.199),
                (1.799, 0.234),
                (1.819, 0.276),
                (1.83, 0.324),
                (1.829, 0.371),
                (1.821, 0.414),
                (1.811, 0.453),
                (1.795, 0.467),
            ],
        ),
    ]
    for n, phase, profile in courses:
        count = (144 if small else 336) // n
        for j in range(n):
            a = tau * (j + phase) / n - 0.067
            b = a + tau / n
            turn(shield, "c1-pica", profile, count, arc=(a, b))
            if n > 1:
                pipe(seam, "c1-felt", [radial(a, r, z) for r, z in profile], 0.0047, 6)
                if not small:
                    pipe(seam, "c1-seal", [radial(a + 0.0018, r, z - 0.002) for r, z in profile], 0.0026, 5)
                    pipe(
                        seam, "c1-flax", [radial(a - 0.002, r, z - 0.002) for r, z in profile[:3]], 0.0021, 5
                    )
        r, z = profile[-1]
        ring(seam, "c1-felt", r, z, 0.0043, 144 if small else 336, 6)
        if not small:
            ring(seam, "c1-flax", r - 0.004, z - 0.002, 0.0022, 336, 5)
    c1_surface(
        finish(shield, "c101-pica-x", root, courses=len(courses), tiles=sum(q[0] for q in courses)), True
    )
    turn(seam, "c1-seal", [(1.798, 0.461), (1.808, 0.486), (1.805, 0.51)], 192)
    ring(seam, "c1-scar", 1.812, 0.471, 0.009, 192)
    finish(seam, "c101-shield-joints", root)


def c1_patch(s, start, end, z0, z1, n, depth=0, key="c1-cloth"):
    profile = (
        [(c1r(z0) + depth, z0)] + [(r + depth, z) for r, z in C1 if z0 < z < z1] + [(c1r(z1) + depth, z1)]
    )
    turn(s, key, profile, n, arc=(start, end))


def c1_socket(s, a, z, rx, rz, levels, n, corner=2, skew=0):
    rows = []
    for radius, d, key in levels:
        row = []
        for j in range(n):
            c, t = cos(tau * j / n), sin(tau * j / n)
            f = radius / (abs(c) ** corner + abs(t) ** corner) ** (1 / corner)
            h = z + t * f * rz
            row.append(radial(a + (c + skew * t) * f * rx / c1r(z), c1r(h) + d, h))
        if rows:
            loft(s, key, [rows[-1], row])
        rows.append(row)
    loft(s, levels[-1][2], [rows[-1], [radial(a, c1r(z) + levels[-1][1] - 0.002, z)]])


def c1_jets(root, small):
    s = skin()
    shell = skin()
    # Photographs show dark shallow cups on some axes and deeper open bells
    # on others. Cut eighteen apertures through four recessed black fields.
    for j in range(4):
        center = pi * (j + 0.5) / 2
        n = 4 if j in (0, 2) else 5
        half = 0.34 if n == 4 else 0.393
        left, right = center - half, center + half
        c1_patch(shell, left, right, 0.49, 1.374, 24, -0.124, "c1-seal")
        for d in range(n):
            k = d if j < 2 else n - 1 - d
            z = (0.934, 1.083, 0.777, 0.941, 0.812)[k]
            height = (0.133, 0.218, 0.164, 0.13, 0.171)[k]
            a = left + 2 * half * (d + 0.5) / n
            size = 0.137 if n == 4 else 0.119
            start = left + 2 * half * d / n
            end = start + 2 * half / n
            outline = 1.6 * size
            for t in (-1, 1):
                lo, hi = (0.538, z - height * 1.23) if t == -1 else (z + height * 1.23, 1.35)
                if k == 1 and t == 1 or k == 2 and t == -1:
                    continue
                if hi > lo:
                    c1_patch(shell, start + 0.001, end - 0.001, lo, hi, 7)
                    for axis in (start + 0.016, end - 0.016):
                        h = lo + 0.022
                        bolt(s, "c1-brass", axis, c1r(h) - 0.006, h, 0.008, 0.014, n=8)
            c1_socket(
                s,
                a,
                z,
                size,
                height,
                [
                    (1.12, 0.009, None),
                    (1.087, 0.019, "c1-scar" if j == 0 else "c1-brass"),
                    (1.027, 0.027, "bell-alloy"),
                    (1, 0.021, "titanium"),
                    (0.972, 0.016, "c1-dark" if j == 0 else "c1-felt"),
                    (0.944, -0.013, "c1-dark"),
                    (0.811, -0.063, "c1-seal" if j == 0 else "c1-felt"),
                    (0.56, -0.109, "shadow"),
                ],
                20 if small else 56,
                2.26,
                0.073 * (-1) ** k,
            )
            if (j in (0, 3) and k in (0, 1, 2)) or (j in (1, 2) and k == 1):
                c1_socket(
                    s,
                    a,
                    z,
                    size * 0.867,
                    height * 0.84,
                    [
                        (1, -0.012, None),
                        (0.984, 0.019, "seal"),
                        (0.91, 0.033, "engine-alloy"),
                        (0.813, 0.037, "c1-dark"),
                        (0.423, 0.04, "c1-dark"),
                    ],
                    16 if small else 44,
                )
            if not small:
                for sign in (-1, 1):
                    side = a + sign * outline / c1r(z) * 0.579
                    for h in [0.555, 1.333]:
                        bolt(s, "bell-alloy", side, c1r(h) - 0.11, h, 0.012, 0.009, n=12)
                        bolt(s, "c1-seal", side, c1r(h) - 0.105, h, 0.006, 0.006, n=6)
    c1_surface(finish(shell, "c101-jet-bays", root, clusters=4))
    finish(s, "c101-draco", root, apertures=18)


def c1_back(root, small):
    panels = skin()
    trim = skin()
    N = 144 if small else 312
    turn(panels, "c1-cloth", C1[:3], N)
    turn(panels, "c1-cloth", C1[5:], N)
    ring(trim, "c1-felt", 1.563, 1.38, 0.008, N)
    ring(trim, "c1-flax", 1.564, 1.392, 0.008, N)
    ring(trim, "c1-felt", 1.821, 0.491, 0.005, N)
    for j in range(4):
        mid = j * pi / 2
        left = mid - pi / 4 + (0.393 if j % 2 == 0 else 0.34)
        right = mid + pi / 4 - (0.34 if j % 2 == 0 else 0.393)
        c1_patch(panels, left, right, 0.489, 1.384, N // 8)
        for a in [left, left + 0.037, right - 0.007]:
            tube(trim, "c1-scar", [radial(a, c1r(h), h) for h in (0.493, 0.563, 1.36, 1.384)], 0.005, 6)
        c1_patch(trim, left, right, 0.548, 0.555, N // 8, 0.001, "c1-felt")
        for i in range(10):
            bolt(trim, "c1-felt", left + (i + 0.5) * (right - left) / 10, 1.814, 0.504, 0.01, 0.014, n=8)
        for d in (-1, 1):
            if j == 1:
                if d < 0:
                    # Identification plate on the relatively clean panel, next
                    # to a heat-stained recovery fitting with an exposed strap.
                    wrap_patch(trim, "c1-flax", C1, 1.23, 0.71, 0.251, 0.29, 0.034, 0.005)
                    wrap_patch(trim, "c1-seal", C1, 1.23, 0.596, 0.247, 0.087, 0.007, 0.011, n=6)
                    wrap_patch(trim, "c1-collar", C1, 1.23, 0.601, 0.113, 0.012, 0.003, 0.015, n=4)
                    continue
                c1_socket(
                    trim,
                    1.745,
                    0.967,
                    0.135,
                    0.189,
                    [(1.11, 0.001, None), (0.996, 0.017, "c1-felt"), (0.91, 0.007, "c1-seal")],
                    32,
                )
                continue
            a = mid + d * 0.189
            h = 0.918 if d < 0 else 1.007
            if j % 2:
                c1_socket(
                    trim,
                    a,
                    0.876,
                    0.16,
                    0.153,
                    [
                        (1.04, 0.001, None),
                        (1, 0.012, "c1-scar"),
                        (0.975, 0.017, "c1-flax"),
                        (0.86, 0.017, "c1-flax"),
                        (0.84, 0.014, "seal"),
                        (0.79, 0.006, "c1-brass"),
                        (0.776, 0.005, "c1-dark"),
                    ],
                    24 if small else 60,
                )
                for k in range(12):
                    ang = k * tau / 12
                    z = 0.876 + 0.136 * sin(ang)
                    bolt(trim, "c1-scar", a + 0.087 * cos(ang), c1r(z) + 0.011, z, 0.008, 0.011, n=8)
                continue
            c1_socket(
                trim,
                a,
                h,
                0.125,
                0.166 if d < 0 else 0.098,
                [
                    (1.16, 0.001, None),
                    (1.116, 0.009, "c1-flax"),
                    (1, 0.01, "c1-felt"),
                    (0.957, 0.018, "c1-scar"),
                    (0.838, 0.019, "c1-scar"),
                    (0.686, 0.006, "c1-seal"),
                    (0.53, 0.005, "shadow"),
                ],
                28,
                10,
            )
            if d > 0:
                for t in (-1, 1):
                    for e in (-1, 1):
                        z = h + t * 0.083
                        bolt(trim, "latch-alloy", a + e * 0.065, c1r(z) + 0.013, z, 0.009, 0.012, n=8)
                capsule_lid(trim, C1, a, 0.735, 0.201, 0.309, 0.034, "c1-scar", "c1-flax")
                for t in (-1, 1):
                    for e in (-1, 1):
                        z = 0.735 + t * 0.117
                        bolt(trim, "c1-brass", a + e * 0.042, c1r(z) + 0.019, z, 0.02, 0.01, n=16)
                        bolt(trim, "seal", a + e * 0.042, c1r(z) + 0.025, z, 0.012, 0.007)
            else:
                plate(trim, "c1-scar", a, c1r(h) + 0.009, h, 0.046, 0.17, 0.037, 0.008)
    # Fitted skin and the lip of the large service panel. Keep the second
    # round windows flush and smaller on the adjacent two quadrants.
    for j in range(12):
        a = j * pi / 6 + 0.32
        tube(trim, "c1-flax", [radial(a, r, z) for r, z in C1[5:]], 0.005, 6)
        for i in range(4 if small else 19):
            h = 1.461 + i * (1.24 / (3 if small else 18))
            bolt(trim, "c1-felt", a + 0.013, c1r(h) - 0.004, h, 0.005, 0.008, n=7)
    for a in (0, 1.248, pi, 3 * pi / 2):
        large = a in (0, pi)
        r, h = (0.215, 1.89) if large else (0.164, 2.068)
        if large:
            for w, dep, finish1 in [
                (1.137, 0.008, "c1-felt"),
                (1.118, 0.013, "c1-flax"),
                (1.093, 0.019, "c1-cloth"),
            ]:
                wrap_patch(
                    panels, finish1, C1, a, 1.958, w, w - 0.055, 0.153, dep, 0.005, 10 if small else 24
                )
        depth = 0.024 if large else 0
        c1_socket(
            trim,
            a,
            h,
            r,
            r,
            [
                (scale, depth + offset, key)
                for scale, offset, key in [
                    (1.053, 0.002, None),
                    (1.025, 0.009, "c1-felt"),
                    (1, 0.014, "c1-brass"),
                    (0.981, 0.024, "c1-brass"),
                    (0.732, 0.024, "c1-brass"),
                    (0.707, 0.02, "c1-scar"),
                    (0.684, 0.008, "c1-seal"),
                    (0.666, 0.004, "c1-dark"),
                    (0.61, 0.005, "c1-mica"),
                    (0.32, 0.009, "c1-mica"),
                ]
            ],
            32 if small else 96,
        )
        for t in range(8):
            phi = t * tau / 8
            z = h + r * 0.9 * sin(phi)
            bolt(
                trim, "c1-scar", a + r * 0.9 / c1r(h) * cos(phi), c1r(z) + depth + 0.021, z, 0.006, 0.007, n=8
            )
        if large:
            for d in (-1, 1):
                for i in (-1, 0, 1):
                    z = h + 0.062 * i
                    bolt(trim, "c1-scar", a + 0.259 * d, c1r(z) + 0.019, z, 0.011, 0.012, n=10)
            for z in (h - 0.261, h + 0.26):
                for d in (-1, 1):
                    bolt(trim, "c1-scar", a + 0.04 * d, c1r(z) + 0.019, z, 0.012, 0.013, n=10)
    c1_surface(finish(panels, "c101-backshell", root))
    finish(trim, "c101-windows", root, portholes=4)


def c1_crown(root, small):
    s = skin()
    N = 120 if small else 288
    turn(
        s,
        "c1-collar",
        [
            (1.146, 2.814),
            (1.147, 2.828),
            (1.075, 2.908),
            (1.049, 2.946),
            (1.048, 3.125),
            (1.04, 3.145),
            (1.029, 3.153),
            (0.973, 3.153),
            (0.954, 3.136),
            (0.954, 2.925),
        ],
        N,
    )
    turn(s, "c1-dark", [(0.954, 3.109), (0.948, 3.098), (0.946, 2.831), (0.799, 2.769), (0, 2.769)], N)
    for r, z, key in [
        (1.155, 2.796, "c1-scar"),
        (1.149, 2.82, "c1-flax"),
        (1.14, 2.845, "c1-felt"),
        (0.94, 3.108, "latch-alloy"),
        (0.93, 2.919, "c1-felt"),
        (0.909, 2.849, "latch-alloy"),
        (0.791, 2.796, "titanium"),
        (0.622, 2.811, "brass"),
    ]:
        ring(s, key, r, z, 0.012, N)
    drum(s, "engine-alloy", 0.733, 2.78, 2.8, N, bevel=0.006)
    drum(s, "carbon-satin", 0.587, 2.795, 2.813, N, bevel=0.007)
    for i in range(72):
        a = i * tau / 72
        bolt(s, "c1-brass", a, 1.145, 2.822, 0.014, 0.015, n=12)
        bolt(s, "c1-dark", a, 1.159, 2.822, 0.007, 0.007, n=6)
        if i % 2 == 0:
            plate(s, "latch-alloy", a, 0.928, 3, 0.022, 0.199, 0.032, 0.004)
            if not small:
                for h in (2.946, 3.045):
                    bolt(s, "c1-scar", a, 0.901, h, 0.006, 0.019, n=10)
            drum(s, "c1-felt", 0.008, 3.152, 3.157, 8, radial(a, 1.01, 0))
        if i % 6 == 0:
            plate(s, "c1-flax", a, 0.821, 2.808, 0.079, 0.048, 0.135, 0.013)
            for d in (-1, 1):
                plate(s, "bell-alloy", a, 0.899, 2.832, 0.012, 0.086, 0.072, 0.004, d * 0.04)
            drum(s, "c1-scar", 0.022, 2.823, 2.838, 12, radial(a, 0.83, 0))
    for a in (-0.473, 2.317, 4.632):
        for x in (-0.043, 0.043):
            plate(s, "c1-scar", a, 1.13, 2.848, 0.014, 0.093, 0.167, 0.008, x)
        rod(s, "steel", radial(a, 1.185, 2.857, -0.064), radial(a, 1.185, 2.857, 0.064), 0.014, 12)
    finish(s, "c101-crown", root, hoists=3)


def c1_harness(root, small):
    s = skin()
    a = 1.875

    # Two offset channels follow the conical shell down from the top collar
    # to the orange fabric. A burnished lip is still visible on the outer edge.
    def edge(t):
        return 2.317 - 0.563 * t

    def rail(key, b, h0, h1, depth, r):
        tube(
            s,
            key,
            [
                radial(edge(t) + b / c1r(z), c1r(z) + depth, z)
                for t in circle(0, 1, 17)
                for z in [h1 + t * (h0 - h1)]
            ],
            r,
            10,
        )

    for step in range(-5, 6):
        rail("c1-felt" if abs(step) < 5 else "c1-scar", 0.015 * step, 1.208, 2.817, 0.014, 0.013)
    for sign in (-1, 1):
        rail("latch-alloy", sign * 0.068, 1.213, 2.831, 0.033, 0.006)
        for i in range(12):
            t = (i + 0.5) / 12
            h = 2.817 - 1.609 * t
            bolt(s, "steel", edge(t), c1r(h) + 0.016, h, 0.007, 0.016, sign * 0.052, n=8)
        tube(
            s, "c1-scar", [radial(a, c1r(h) + 0.008, h, sign * 0.028) for h in [0.51, 0.55, 1.377]], 0.019, 10
        )
    for k in range(12):
        y = k * 0.013 - 0.078
        h = 0.918 + 0.065 * cos(k * 0.207)
        tube(
            s,
            "c1-orange" if k % 4 else "copper",
            [
                radial(1.75, c1r(z) + rise, z, y)
                for z, rise in [(1.199, 0.063), (1.116, 0.078), (h + 0.047, 0.062), (h, 0.013)]
            ],
            0.012,
            9,
        )
    for x in (-0.083, 0.083):
        plate(s, "bell-alloy", 1.75, c1r(1.177) + 0.059, 1.177, 0.02, 0.08, 0.13, 0.005, x)
    for h in (1.127, 1.209):
        rod(
            s,
            "steel",
            radial(1.75, c1r(h) + 0.093, h, -0.089),
            radial(1.75, c1r(h) + 0.093, h, 0.089),
            0.012,
            16,
        )
    if not small:
        for k in range(9):
            bolt(s, "c1-brass", a, c1r(0.58 + 0.08 * k) + 0.01, 0.58 + 0.08 * k, 0.009, 0.014, n=10)
    finish(s, "c101-recovery-strap", root)


finishes["c1-orange"] = ("ea6b0e", 0.1, 0.52)


def c101(root, small=False):
    for key, path in [("c1-cloth", "back-shell"), ("c1-pica", "pica-x")]:
        tree = material(key).node_tree
        mat = next(n for n in tree.nodes if n.type == "BSDF_PRINCIPLED")
        tex = tree.nodes.new(type="ShaderNodeTexImage")
        tex.image = bpy.data.images.load(C101_MAPS[path], check_existing=False)
        tex.image.pack()
        tex.location = (-712, 354)
        tree.links.new(tex.outputs["Color"], mat.inputs["Base Color"])
    c1_ablator(root, small)
    c1_back(root, small)
    c1_jets(root, small)
    c1_harness(root, small)
    c1_crown(root, small)
    s = skin()
    spacex(s, 0, 1.196, 2.649, 0.285, False, "c1-ink", "c1-collar", "c1-ink")
    s["v"] = [
        (x * (c1r(z) + 0.012 + r - 1.196) / r, y * (c1r(z) + 0.012 + r - 1.196) / r, z)
        for x, y, z in s["v"]
        for r in [sqrt(x * x + y * y)]
    ]
    finish(s, "c101-lettering", root)
