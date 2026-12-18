"""The white September 2018 BFR. Dimensions run from the landing shoes to the nose."""

finishes.update(
    {
        "lunar-tps": ("858992", 0.204, 0.421),
        "flap-side": ("aeb3bd", 0.312, 0.344),
        "window-frame": ("b8c3c6", 0.718, 0.246),
        "stowage": ("707780", 0.267, 0.446),
        "latch": ("9fa1a5", 0.43, 0.36),
        "seal-rubber": ("25282b", 0.162, 0.577),
    }
)

# The rear deck nests above the fixed shoe and the two moving shoes.
MOON_DECK = 4.60
MOON_LEG_RADIUS = 10.17


def lunar_shell(ship):
    s = skin()
    # The lower skin starts just below the bottom corners of the cabin.
    heights = circle(MOON_DECK, 38.62, 17)[:-1] + [55 - 16.38 * t**2 for t in circle(1, 0, 83)]
    for a, b, key in ((-1.422, 1.422, "bfr-white"), (1.422, tau - 1.422, "lunar-tps")):
        angles = circle(a, b, 112)
        rows = [[cabin_point(t, z, 0, 55) for t in angles] for z in heights[:-1]]
        rows.append([cabin_point(0, 55, 0, 55)])
        loft(s, key, rows, closed=False)
    for sign in (-1, 1):
        tube(s, "flap-side", [cabin_point(sign * 1.422, z, 0, 55) for z in heights], 0.017, 8)
    # Flush bands stay subdued on the white composite finish.
    for z in (18.734, 26.275, 37.234):
        for a, b, key in ((-1.422, 1.422, "gelcoat"), (1.422, tau - 1.422, "flap-side")):
            band(s, key, 4.502, z, 0.012, 124, (a, b))
    for d in (-1, 1):
        for z in (17.632, 36.817):
            for j in (-1, 0, 1):
                a = d * (1.325 + 0.043 * j)
                bolt(s, "gelcoat", a, 4.474, z, 0.079, 0.048, 0, 32)
                bolt(s, "bfr-edge", a, 4.514, z, 0.066, 0.017, 0, 28)
                bolt(s, "seal", a, 4.528, z, 0.043, 0.011, 0, 24)
    finish(s, "lunar-composite-shell", ship)


def lunar_canopy(ship):
    glass_decks(
        ship,
        55,
        [
            (39.31, 0.398, 1.233, 21, 1),
            (41.053, 0.415, 1.224, 21, 1),
            (42.798, 0.438, 1.216, 21, 1),
            (44.529, 0.439, 1.198, 19, 1),
            (46.215, 0.462, 1.175, 19, 1),
            (47.933, 0.468, 1.153, 17, 1),
        ],
    )

    # Wrap the triangular mullions around the measured nose curve rather
    # than spanning the curved panes with straight chords.
    def pt(u, t, offset):
        return cabin_point(
            u * (1.104 - 0.089 * t - 0.097 * t**6),
            49.105 + 5.067 * t + 0.31 * u**14 * (1 - 2 * t),
            offset,
            55,
        )

    s = skin()
    for depth, w, key in [
        (0.011, 0.032, "gelcoat"),
        (0.024, 0.022, "window-frame"),
        (0.036, 0.011, "cabin-black"),
        (0.052, 0, "cabin-a"),
    ]:
        loft(
            s,
            key,
            [[pt(u, t, depth) for u in circle(-1 - w, 1 + w, 84)] for t in circle(-w * 0.7, 1 + w * 0.7, 51)],
            closed=False,
        )
    for u in (-1, 1):
        tube(s, "window-frame", [pt(u, t, 0.063) for t in circle(0, 1, 46)], 0.028, 9)
    levels = [(0, 8), (0.319, 7), (0.657, 6), (1, 5)]
    for j, (v, n) in enumerate(levels):
        tube(
            s,
            "window-frame",
            [pt(u, v, 0.063) for u in circle(-1, 1, 87)],
            0.029 if j in (0, 3) else 0.021,
            9,
        )
        for i in range(n + 1):
            u = 2 * i / n - 1
            p = pt(u, v, 0.057)
            rod(s, "steel", Vector(radial(u, 0.014, 0)) + Vector(p), p, 0.036, 10)
            if j == 3:
                continue
            up, m = levels[j + 1]
            for k in (i - 1, i):
                if k < 0 or k > m or (i == 0 and k == 0) or (i == n and k == m):
                    continue
                end = 2 * k / m - 1
                line = [pt(u + (end - u) * f, v + (up - v) * f, 0.06) for f in circle(0, 1, 19)]
                tube(s, "window-frame", line, 0.022, 8)
    finish(s, "lunar-observation-canopy", ship, panels=39)


def foil(s, paint, sections):
    # Sections are measured across the span. Tangent thickness rolls off
    # toward each leading edge and leaves a short, radiused trailing edge.
    rows = []
    for r, z0, z1, h in sections:
        row = []
        for side in (1, -1):
            for i in range(32):
                t = (1 - cos(pi * (i if side > 0 else 32 - i) / 32)) / 2
                v = (1 - (2 * t - 1) ** 8) ** 0.49
                row.append((side * h * v * (0.763 + 0.39 * t - 0.307 * t * t), -r, z0 + t * (z1 - z0)))
        rows.append(row)
    loft(s, paint, rows, caps=True)


def footpad(wing):
    s = skin()
    drum(s, "seal-rubber", 0.432, 0, 0.137, 68, bevel=0.033)
    drum(s, "steel", 0.461, 0.121, 0.233, 68, bevel=0.016)
    turn(
        s,
        "bfr-white",
        [
            (0.422, 0.187),
            (0.482, 0.238),
            (0.498, 0.337),
            (0.484, 2.791),
            (0.481, 2.983),
            (0.438, 3.157),
            (0.351, 3.289),
            (0.192, 3.418),
            (0.073, 3.448),
            (0, 3.456),
        ],
        80,
    )
    for z in (0.284, 0.374):
        ring(s, "gelcoat", 0.487, z, 0.023, 80, 9)
    for i in range(12):
        a = i * tau / 12
        drum(s, "titanium", 0.022, 0.113, 0.145, 8, radial(a, 0.439, 0))
        bolt(s, "bfr-edge", a, 0.487, 0.355, 0.024, 0.017)
    for r in (0.099, 0.234, 0.332, 0.368):
        ring(s, "titanium", r, 0.006, 0.006, 54)
    finish(s, "landing-shoe", wing, (0, -MOON_LEG_RADIUS, 0))


def moon_tail(ship):
    for j, a in enumerate((0, tau / 3, -tau / 3)):
        # At the dorsal station the third leg is rigid. Only the two
        # lateral stations receive longitudinal hinge fairings.
        name = "aft-leg-" + str(j + 1)
        mount = node(name, ship, az=a, articulation="fixed" if j == 0 else "hinged")
        s = skin()
        if j:
            foil(
                s,
                "flap-side",
                [
                    (4.166, 4.61, 18.77, 0.891),
                    (4.46, 4.691, 18.345, 0.813),
                    (4.683, 4.807, 17.561, 0.578),
                    (4.884, 4.902, 16.63, 0.451),
                ],
            )
            drum(s, "seal-rubber", 0.479, 4.802, 16.993, 48, (0, -4.818, 0), 0.093)
            for i in range(5):
                z = 5.167 + i * 2.209
                drum(s, "titanium", 0.503, z, z + 2.145, 48, (0, -4.834, 0), 0.038)
            for z in (4.717, 16.19):
                drum(s, "flap-side", 0.527, z, z + 0.732, 48, (0, -4.786, 0), 0.063)
                ring(s, "steel", 0.521, z + 0.25, 0.018, 42, 8, (0, -4.786, 0))
            sections = [
                (4.992, 4.888, 16.708, 0.381),
                (5.299, 4.674, 16.218, 0.38),
                (5.671, 4.391, 15.638, 0.376),
            ]
        else:
            sections = [
                (4.166, 4.61, 19.45, 0.962),
                (4.51, 4.61, 18.979, 0.739),
                (4.617, 4.607, 18.451, 0.579),
                (4.83, 4.578, 17.5, 0.466),
                (5.18, 4.357, 16.497, 0.416),
                (5.671, 3.935, 15.638, 0.391),
            ]
        for r in circle(5.857, 9.43, 23):
            f = (r - 5.671) / 3.759
            sections.append(
                (
                    r,
                    (4.391 if j else 3.935) * (1 - f) + 0.639 * f,
                    15.638 - 11.176 * f,
                    0.376 - 0.105 * f + 0.083 * f**10,
                )
            )
        sections.extend(
            [
                (9.546, 0.512, 4.136, 0.395),
                (9.73, 0.36, 3.755, 0.426),
                (9.901, 0.289, 3.46, 0.457),
                (10.165, 0.294, 3.381, 0.436),
            ]
        )
        foil(s, "bfr-white" if not j else "flap-side", sections)
        # Narrow erosion strip on the leading edge.
        tube(s, "gelcoat", [(0, -r, z1 - 0.025) for r, _, z1, _ in sections[2:]], 0.038, 8)
        finish(s, "leg-surface-" + str(j + 1), mount)
        footpad(mount)


def moon_canards(ship):
    # The orbit view shows a short root above the darker belly. The hinge
    # follows the cylindrical axis and a fillet returns to the curved hull.
    for i, d in enumerate((-1, 1)):
        a = d * 1.649
        s = skin()
        sections = [
            (0.59, 47.34, 53.734, 0.17),
            (1.716, 47.15, 53.501, 0.279),
            (2.388, 46.88, 53.03, 0.298),
            (3.036, 46.539, 52.125, 0.285),
            (3.819, 46.226, 50.881, 0.251),
            (4.236, 46.013, 50.245, 0.217),
            (4.77, 45.736, 49.396, 0.191),
            (6.14, 45.012, 47.169, 0.142),
            (6.35, 44.966, 46.864, 0.136),
            (6.498, 44.994, 46.536, 0.132),
            (6.544, 45.087, 46.447, 0.116),
            (6.56, 45.147, 46.372, 0.074),
        ]
        foil(s, "bfr-white", sections)
        tube(s, "lunar-tps", [(0, -r, z1 - 0.022) for r, _, z1, _ in sections], 0.037, 8)
        root = []
        for z in circle(46.35, 52.546, 40):
            r, shift = bfr_curve(z, 55)
            root.append((0, -sqrt(max(0, r * r - shift * shift)) - shift * 0.078 - 0.015, z))
        tube(s, "seal-rubber", root, [0.273 - 0.135 * u for u in circle(0, 1, 40)], 16)
        for j in range(6):
            tube(
                s,
                "engine-alloy",
                root[2 + j * 6 : 8 + j * 6],
                [0.272 - 0.135 * u for u in circle((j * 6 + 2) / 40, (j * 6 + 7) / 40, 5)],
                16,
            )
        finish(s, "forward-fin-" + str(i + 1), ship, az=a, articulation="canard")


def lunar_deck(ship):
    s = skin()
    z = MOON_DECK
    turn(
        s,
        "flap-side",
        [
            (4.361, z + 0.513),
            (4.376, z + 0.036),
            (4.43, z),
            (4.48, z),
            (4.501, z + 0.029),
            (4.503, z + 0.148),
            (4.499, z + 0.168),
        ],
        176,
    )
    turn(
        s,
        "carbon-satin",
        [
            (2.779, z + 3.372),
            (2.731, z + 0.24),
            (2.849, z + 0.112),
            (4.335, z + 0.112),
            (4.391, z + 0.141),
            (4.394, z + 0.316),
        ],
        176,
    )
    drum(s, "titanium", 2.776, z + 3.223, z + 3.417, 124)
    ring(s, "steel", 4.361, z + 0.062, 0.032, 158, 8)
    ring(s, "titanium", 2.779, z + 0.175, 0.056, 128, 8)
    finish(s, "aft-bay-ring", ship)
    s = skin()
    # Twelve visible covers in the rear illustration share one mesh.
    # Their rounded corners leave a small shadow gap over the black annulus.
    for key, r0, r1, z0, span in (
        ("seal-rubber", 2.794, 4.166, 0.081, 0.254),
        ("latch", 2.843, 4.127, 0.074, 0.242),
        ("stowage", 2.865, 4.106, 0.069, 0.239),
    ):
        rows = []
        for v in circle(-1, 1, 32):
            w = span - 0.029 * v**16
            r = (r0 + r1 + v * (r1 - r0)) / 2
            rows.append([radial(t, r, z + z0 + 0.014 * v**16) for t in circle(-w, w, 33)])
        loft(s, key, rows, closed=False)
        # Return the recessed perimeter to the thermal backing.
        for edge in (rows[0], rows[-1][::-1], [r[0] for r in rows][::-1], [r[-1] for r in rows]):
            loft(s, key, [edge, [(x, y, z + 0.128) for x, y, _ in edge]], closed=False)
    for d in (-1, 1):
        for r in (2.993, 4.006):
            drum(s, "titanium", 0.025, z + 0.057, z + 0.074, 8, radial(d * 0.194, r, 0))
        at = radial(0.134 * d, 4.219, 0)
        drum(s, "steel", 0.062, z + 0.089, z + 0.125, 16, at, 0.006)
        drum(s, "seal-rubber", 0.036, z + 0.081, z + 0.108, 8, at)
    box(s, "latch", (0, -3.956, z + 0.067), (0.33, 0.11, 0.035), bevel=0.016)
    box(s, "seal-rubber", (0, -3.956, z + 0.053), (0.278, 0.052, 0.017), bevel=0.006)
    panel = finish(s, "aft-hatch-1", ship, az=pi / 12)
    for j in range(1, 12):
        linked(panel, ship, "aft-hatch-" + str(j + 1)).rotation_euler.z = pi / 12 + j * pi / 6
    layout = [((0, 0, z + 0.27), 0)]
    for i in range(6):
        a = i * pi / 3
        layout.append((radial(a, 1.781, z + 0.27), a))
    concept_motors(ship, "raptor-ship", layout, 0.641, 3.171)


def bfr_moon(root):
    big_booster(root, 63 + MOON_DECK)
    ship = node("ship", root, (0, 0, 63))
    lunar_shell(ship)
    moon_tail(ship)
    moon_canards(ship)
    lunar_canopy(ship)
    lunar_deck(ship)
