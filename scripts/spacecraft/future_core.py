"""2010 SpaceX comparison plate. Stations in metres read from its 400 ft scale.
Only the core diameters and first-stage engine counts are tabulated.
"""

finishes.update(
    {
        "pearl-skin": ("eeeeef", 0.31, 0.337),
        "pearl-seam": ("bcbec5", 0.42, 0.379),
        "smoke-metal": ("79777b", 0.58, 0.316),
        "ink-blue": ("134c86", 0.24, 0.35),
        "cloth-joint": ("56555a", 0.25, 0.49),
    }
)


def scallop(root, key, a, r, lo, reach, width, depth, shoulder):
    # A half ellipse on the curved skirt, swelling into a rounded shoulder,
    # with a separate lower shoe. The root of each section follows the skin.
    skin_limit = r - 0.03

    def pt(t, s, k, scale, eps=0):
        x = width * (scale + eps) * cos(t)
        y = sqrt(skin_limit**2 - x * x) + depth * (k + eps) * sin(t) ** 0.79
        return (x, -y, lo + s * reach)

    def curve(s, k, scale, eps=0):
        return [pt(t, s, k, scale, eps) for t in circle(pi, 0, 44)]

    pod = skin()
    # Viewed down +Z, the outside contour runs from -X to +X on the near face.
    rows = [
        curve(0.003, 0.947, 0.918),
        curve(0.012, 0.987, 0.946),
        curve(0.037, 0.989, 0.95),
        curve(0.051, 0.977, 0.955),
        curve(0.082, 0.977, 0.961),
    ]
    rows.extend(
        curve(0.082 + (shoulder - 0.082) * i / 16, 0.977 - 0.139 * i / 16, 0.961 - 0.047 * i / 16)
        for i in range(1, 17)
    )
    rows += [
        curve(shoulder + (1 - shoulder) * sin(t), 0.838 * cos(t) ** 1.9, 0.914 * cos(t) ** 1.5)
        for t in circle(0, pi / 2, 24)[1:-1]
    ]
    loft(pod, "pearl-skin", rows, False)
    loft(pod, "engine-alloy", [curve(0.001, 0.015, 0.01), rows[0]], False)
    for s, k, sc in ((0.043, 0.986, 0.956), (shoulder, 0.84, 0.917)):
        tube(pod, "smoke-metal", curve(s, k, sc, 0.004), 0.022, 9)
        tube(pod, "rim", curve(s + 0.008, k, sc, 0.007), 0.011, 7)
    # Skirt undersides are not shown in the elevation. Use a removable
    # inset shoe and fastener row, contained within the drawn projection.
    h = lo + 0.002
    edge = [(x, y, h) for x, y, z in curve(0.001, 0.873, 0.824)]
    tube(pod, "alloy-wrap", edge, 0.027, 9)
    for i in range(2, 21):
        x, y, _ = pt(pi * i / 22, 0, 0.784, 0.741)
        if x * x + y * y > (r + 0.086) ** 2:
            drum(pod, "rim", 0.026, -0.021, 0.028, 6, (x, y, h))
    boss = (0, -r - depth * 0.381, h)
    d = 0.29 * min(depth, width)
    drum(pod, "seal", d + 0.029, -0.022, 0.03, 52, boss, 0.009)
    drum(pod, "titanium", d, -0.044, 0.015, 52, boss, 0.012)
    ring(pod, "steel", d * 0.768, -0.042, 0.013, 48, 7, boss)
    for j in range(6):
        b = tau * j / 6
        drum(
            pod,
            "engine-alloy",
            0.022,
            -0.059,
            -0.036,
            6,
            (d * 0.631 * cos(b), boss[1] + d * 0.631 * sin(b), h),
        )
    box(pod, "steel", (0, boss[1], h - 0.054), (d * 0.76, 0.064, 0.042), 0, 0.014)
    # Small pins below the shoulder joint.
    for i in range(1, 14):
        t = pi * i / 14
        x, y, z = pt(t, shoulder - 0.017, 0.852, 0.92, 0.006)
        rod(pod, "engine-alloy", (x, y + 0.037, z), (x, y - 0.014, z), 0.02, 6)
    return finish(pod, key, root, origin, a)


def comparison_barrel(first, r, deck, low, join, cut, step, count, word_center):
    s = skin()
    drum(s, "smoke-metal", r - 0.002, deck + 0.052, low + 0.108, 176, bevel=0.051)
    drum(s, "pearl-skin", r, low, join, 192, bevel=0.034)
    for z in (deck + 0.108, low - 0.198, low + 0.153, join - 0.205):
        band(s, "titanium", r + 0.003, z, 0.036, 192)
    for i in range(1, count):
        z = low + (join - low) * i / count
        band(s, "pearl-seam", r + 0.002, z, 0.018, 192)
        band(s, "enamel", r + 0.004, z + 0.022, 0.012, 192)
    for i in range(28):
        a = tau * i / 28
        plate(s, "alloy-wrap", a, r, deck + 0.19, 0.127, 0.231, 0.038, 0.011)
        bolt(s, "steel", a, r + 0.018, deck + 0.18, 0.026, 0.018)
        bolt(s, "seal", a, r + 0.001, low - 0.097, 0.017, 0.019)
    # Only two restrained longitudinal covers on the reverse side.
    for a in (2.045, 4.238):
        z0 = low + (join - low) * 0.154
        for dx, d, w in ((0, 0.089, 0.205), (-0.024, 0.119, 0.074)):
            plate(s, "pearl-skin", a, r + 0.013, (join - 0.409 + z0) / 2, w, join - 0.409 - z0, d, 0.039, dx)
        for i in range(count * 2):
            z = z0 + 0.16 + (join - z0 - 0.709) * i / (2 * count - 1)
            plate(s, "pearl-seam", a, r + 0.045, z, 0.243, 0.061, 0.099, 0.013)
            for dx in (-0.087, 0.087):
                bolt(s, "steel", a, r + 0.094, z, 0.011, 0.008, dx)
        for z in (z0 - 0.27, join - 1.53):
            hatch(s, a + 0.14, z, 0.462, 0.529, r, "pearl-skin")
    finish(s, "pearl-barrel", first)

    ink = skin()
    pitch = step * 1.996
    for az in (0, pi):
        for i, ch in enumerate("SPACEX"):
            for j, path in enumerate(glyphs[ch]):
                key = "pearl-skin" if ch == "P" and j else "ink-blue"
                if ch == "X" and j == 2:
                    key = "early-blue"
                decal(
                    ink,
                    key,
                    az,
                    r + 0.013 + j * 0.002,
                    word_center + (2.5 - i) * pitch,
                    [((x - 0.5) * step, (y - 0.5) * step * 0.719) for x, y in path],
                )
    finish(ink, "vertical-2010-type", first)

    # Open lip, dome and inner ribs become visible in the exploded view.
    s = skin()
    turn(
        s,
        "titanium",
        [
            (r * 0.989, join - 0.044),
            (r * 0.967, join + 0.116),
            (r * 0.921, join + 0.218),
            (r * 0.68, join + 0.448),
            (r * 0.414, join + 0.614),
            (r * 0.226, join + 0.696),
            (0, join + 0.726),
        ],
        144,
    )
    turn(
        s,
        "carbon-satin",
        [
            (r - 0.092, join - 0.01),
            (r, join - 0.062),
            (r, join + 0.013),
            (r, cut - 0.066),
            (r - 0.009, cut - 0.025),
            (r - 0.032, cut),
            (r - 0.086, cut),
            (r - 0.092, cut - 0.041),
            (r - 0.092, join - 0.01),
        ],
        176,
    )
    for z in (join + 0.065, cut - 0.139):
        band(s, "carbon", r + 0.007, z, 0.126, 176)
        band(s, "smoke-metal", r + 0.011, z + 0.097, 0.034, 176)
    for a in circle(0, tau, 24)[:-1]:
        plate(s, "cloth-joint", a, r - 0.086, (join + cut) / 2, 0.119, cut - join - 0.275, 0.094, 0.019)
        for z in (join + 0.074, cut - 0.144):
            bolt(s, "titanium", a, r + 0.007, z, 0.023, 0.015)
    for a in (0.93, 3.52, 5.397):
        hatch(s, a, join + 0.816, 0.464, 0.491, r, "carbon-satin")
    finish(s, "open-composite-interstage", first)


def six_metre_lower(root):
    first = node("first-stage", root)
    comparison_barrel(first, 3, 3.484, 6.909, 39.386, 48.066, 2.245, 7, 24.617)
    layout = [(radial(a, 1.573, 0), a) for a in (pi / 3, pi, 5 * pi / 3)]
    concept_deck(first, 3, 3.484, layout, 1.284)
    return first


def quartet(first):
    pod = scallop(first, "skirt-blister-1", pi / 4, 3, 3.517, 6.128, 1.387, 1.96, 0.549)
    for i in range(1, 4):
        copy = linked(pod, first, "skirt-blister-" + str(i + 1))
        copy.rotation_euler.z = pi / 4 + i * pi / 2
