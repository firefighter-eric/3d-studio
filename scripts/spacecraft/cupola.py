"""Inspiration4, C207. Substitutes a shallow glass segment for the capture ring."""

from math import asin

finishes.update(
    {
        "viewing-dome": ("8ab8d1", 0.287, 0.089),
        "perimeter-glass": ("7fa5b9", 0.489, 0.124),
        "cushion": ("31323b", 0.041, 0.627),
        "holder": ("252631", 0.43, 0.401),
        "sky-ring": ("c6c8ce", 0.485, 0.322),
        "flight-four": ("17243b", 0.087, 0.384),
    }
)


def circled_four(s, a, z):
    k = "flight-four"
    rows = []
    for r in (0.112, 0.127):
        rows.append([radial(a + r * cos(t) / 1.506, 1.51, z + r * sin(t)) for t in circle(0, tau, 84)[:-1]])
    loft(s, k, rows[::-1])
    # A slanted numeral, built up from the three strokes over the curved cheek.
    for path in [
        [(-0.033, -0.015), (0.019, 0.054), (0.037, 0.057), (-0.019, -0.017)],
        [(-0.037, -0.031), (-0.033, -0.014), (0.043, -0.014), (0.04, -0.031)],
        [(-0.011, -0.057), (0.019, 0.054), (0.038, 0.061), (0.009, -0.057)],
    ]:
        decal(s, k, a, 1.512, z, path)


def private_markings(capsule):
    ink = skin()
    spacex(ink, 0, 1.509, 6.658, 0.194, False, "navy", "ceramic-white")
    dragon_badge(ink, 0)
    for a in (0, pi):
        flag(ink, a - 1.058, 1.508, 5.754, 0.423)
        circled_four(ink, a + 1.058, 5.754)
    ink["v"] = [
        (x * k, y * k, z)
        for x, y, z in ink["v"]
        for k in [1 + (radius_at(D2_PROFILE, z) - 1.5) / sqrt(x * x + y * y)]
    ]
    finish_capsule(ink, "inspiration-markings", capsule)
    trim = skin()
    for a in (-pi / 2, pi / 2):
        capsule_lid(trim, D2_PROFILE, a, 5.289, 0.174, 0.166, 0.024, "ivory", "ceramic-white")
        outline = [(-0.104, 4.096), (0, 5.143), (0.104, 4.096)]
        panel_line(trim, "ivory", a, outline, 0.004, 0.005)
        for d in (-1, 1):
            for j in range(11):
                z = 4.154 + 0.082 * j
                u = 0.099 * (5.143 - z)
                bolt(trim, "ivory", a + u * d, radius_at(D2_PROFILE, z) - 0.002, z, 0.006, 0.009, n=9)
    finish_capsule(trim, "longitudinal-plates", capsule)


DOME_Z = 7.015
DOME_R = 0.585
DOME_H = 0.46
CURVE = (DOME_R**2 + DOME_H**2) / (2 * DOME_H)
DOME_CENTRE = DOME_Z + DOME_H - CURVE


def vista_glass(cupola):
    # Fit a spherical cap to the reported width and rise. A separate return
    # along the perimeter gives a legible silhouette at grazing incidences.
    s = skin()
    u = asin(DOME_R / CURVE)

    def curve(t):
        return (CURVE * sin(t), DOME_CENTRE + CURVE * cos(t))

    turn(s, "viewing-dome", [curve(t) for t in circle(u, 0, 84)], 244)
    dome = finish(s, "panoramic-glass", cupola)
    mat = material("viewing-dome")
    mat.surface_render_method = "BLENDED"
    shader = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    shader.inputs["Alpha"].default_value = 0.275
    mat.use_backface_culling = False
    return dome


def observation_ring(frame):
    s = skin()
    z = DOME_Z
    turn(
        s,
        "holder",
        [
            (0.528, z - 0.283),
            (0.567, z - 0.261),
            (0.572, z - 0.116),
            (0.622, z - 0.103),
            (0.64, z - 0.092),
            (0.645, z - 0.083),
            (0.641, z - 0.072),
            (0.577, z - 0.011),
            (0.562, z - 0.007),
            (0.547, z - 0.028),
            (0.535, z - 0.138),
            (0.485, z - 0.234),
            (0.471, z - 0.28),
            (0.528, z - 0.283),
        ],
        164,
    )
    turn(
        s,
        "sky-ring",
        [
            (0.637, z - 0.088),
            (0.644, z - 0.069),
            (0.638, z - 0.055),
            (0.613, z + 0.016),
            (0.605, z + 0.021),
            (0.595, z + 0.021),
            (0.588, z + 0.01),
            (0.586, z - 0.007),
        ],
        212,
    )
    ring(s, "seal", 0.588, z + 0.007, 0.0085, 192, 10)
    ring(s, "perimeter-glass", 0.58, z + 0.01, 0.004, 192, 8)
    ring(s, "steel", 0.634, z - 0.075, 0.006, 188, 9)
    ring(s, "cushion", 0.535, z - 0.063, 0.044, 164, 12)
    for j in range(48):
        a = (j + 0.5) * tau / 48
        bolt(s, "latch-alloy", a, 0.619, z - 0.036, 0.005, 0.014, n=9)
        drum(s, "titanium", 0.009, z - 0.119, z - 0.104, 8, radial(a, 0.535, 0))
    finish(s, "cupola-base", frame)
    # Recessed lower hatch and restraint ledge, seen through the glazing.
    s = skin()
    drum(s, "titanium", 0.569, z - 0.366, z - 0.28, 114, bevel=0.016)
    drum(s, "holder", 0.475, z - 0.29, z - 0.272, 112)
    drum(s, "ivory", 0.416, z - 0.28, z - 0.263, 112, bevel=0.008)
    ring(s, "latch-alloy", 0.389, z - 0.266, 0.007, 112)
    drum(s, "rim", 0.092, z - 0.27, z - 0.243, 68, bevel=0.005)
    drum(s, "optical-port", 0.078, z - 0.245, z - 0.231, 72, bevel=0.005)
    rod(s, "steel", (-0.233, -0.058, z - 0.236), (-0.172, -0.209, z - 0.236), 0.012, 14)
    for x, y in ((-0.233, -0.058), (-0.172, -0.209)):
        drum(s, "titanium", 0.019, z - 0.267, z - 0.239, 12, (x, y, 0))
    finish(s, "inner-hatch", frame)

    # The ground mock-up has raised black cushions at the edge of the view.
    # Taper the backs to follow the dome, well inside its curvature.
    for j, angle in enumerate((-pi / 2, pi / 2)):
        if j:
            linked(master, frame, "cupola-rest-2").rotation_euler.z = angle
            continue
        s = skin()
        rows = []
        for x in circle(-1, 1, 40):
            row = []
            height = 0.204 - 0.027 * x * x - 0.055 * x**10
            for u, dr in [
                (-0.076, -0.095),
                (-0.072, -0.026),
                (0, 0),
                (0.55, 0.005),
                (0.91, 0.004),
                (1, -0.003),
                (1, -0.018),
                (0.976, -0.044),
                (0.864, -0.067),
                (0.333, -0.093),
                (0.015, -0.121),
                (-0.077, -0.125),
            ]:
                h = height * u
                r = sqrt((CURVE - 0.031) ** 2 - (z + h - DOME_CENTRE) ** 2)
                row.append(radial(x * 0.302, r + dr, z + h))
            rows.append(row)
        loft(s, "cushion", rows[::-1], caps=True)
        for d in (-1, 1):
            tube(
                s,
                "holder",
                [
                    radial(0.33 * d, r, z + h)
                    for r, h in ((0.462, -0.119), (0.485, -0.053), (0.46, 0.032), (0.433, 0.085))
                ],
                0.016,
                10,
            )
        master = finish(s, "cupola-rest-1", frame, az=angle)


def inspiration_four(root):
    d2_trunk(root)
    capsule = node("dragon-capsule", root, resilience=True)
    d2_hull(capsule, True)
    d2_doors(capsule)
    private_markings(capsule)
    nose_cover(capsule)
    deck = node("forward-bay", capsule)
    docking_deck(deck)
    observatory = node("observatory", deck)
    observation_ring(observatory)
    vista_glass(observatory)
