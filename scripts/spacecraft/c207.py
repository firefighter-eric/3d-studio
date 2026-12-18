"""Resilience exterior plates and civil mission markings."""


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


def c207_markings(capsule, name, badge=False):
    ink = skin()
    spacex(ink, 0, 1.509, 6.658, 0.194, False, "navy", "ceramic-white")
    dragon_badge(ink, 0)
    for a in (0, pi):
        flag(ink, a - 1.058, 1.508, 5.754, 0.423)
        if badge:
            circled_four(ink, a + 1.058, 5.754)
    ink["v"] = [
        (x * k, y * k, z)
        for x, y, z in ink["v"]
        for k in [1 + (radius_at(D2_PROFILE, z) - 1.5) / sqrt(x * x + y * y)]
    ]
    finish_capsule(ink, name, capsule)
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
