"""Short 3.6 m core on the 2010 Future Vehicles chart.
The 2009 guide provides a comparison for the 5.2 m silver fairing only.
"""

finishes.update({"satin-silver": ("dcdee2", 0.556, 0.317), "aluminium-clad": ("b6b9bf", 0.531, 0.408)})


def short_nine_shell(root):
    upper = future_upper(root, 1.8, 37.02, 37.569, 41.685, None, 41.522, 1.382, 4.234)
    ink = skin()
    for a in (0, pi):
        falcon_crest(ink, a, 1.814, 39.574, "pearl-skin", "falcon-red", crest_only=True)
        for j, path in enumerate(glyphs["9"]):
            decal(
                ink,
                "pearl-skin" if j else "carbon",
                a,
                1.814 + j * 0.003,
                38.647,
                [((x - 0.5) * 0.577, y * 0.498) for x, y in path],
            )
    finish(ink, "small-falcon-nine", upper)
    # Figure 5-1 shows a shoulder 8.4 m above the fairing base, with a
    # rounded crown. In the launch vehicle view the transition faces down.
    profile = [
        (1.817, 41.7),
        (1.833, 41.773),
        (1.86, 41.815),
        (2.566, 43.195),
        (2.594, 43.266),
        (2.6, 43.34),
        (2.6, 50.04),
    ]
    for t in circle(0, pi / 2, 56)[1:]:
        profile.append((2.6 * cos(t) * (1 - 0.224 * sin(t) ** 2), 50.04 + 5.56 * sin(t)))
    payload_shell(root, profile, 0.049, paint="satin-silver", locks=19)
    for half in root.children:
        if not half["part"].startswith("fairing-"):
            continue
        s = skin()
        a = 0 if half["part"] == "fairing-left" else pi
        end = (a + 0.0023, a + pi - 0.0023)
        turn(s, "aluminium-clad", [(r + 0.005, z) for r, z in profile[:6]], 112, arc=end)
        for z, h in ((43.426, 0.046), (50.02, 0.03)):
            band(s, "seam", 2.607, z, h, 112, end)
        for b in (a + 0.589, a + pi - 0.589):
            hatch(s, b, 44.362, 0.416, 0.351, 2.6, "satin-silver")
        for i in range(32):
            bolt(s, "rim", a + (i + 0.5) * pi / 32, 2.605, 43.424, 0.015, 0.011)
        finish(s, "silver-crown-trim", half)


def short_nine_lower(root):
    first = node("first-stage", root)
    comparison_barrel(first, 1.8, 3.484, 5.684, 30.936, 37.02, 1.647, 7, 16.238)
    ink = skin()
    for a in (0, pi):
        flag(ink, a, 1.814, 27.78, 1.846)
    finish(ink, "lower-flag", first)
    return first


def single_bell_lower(root):
    first = short_nine_lower(root)
    concept_deck(first, 1.8, 3.484, [(origin, 0)], 1.284)
    s = skin()
    # A bright, short skirt leaves most of the large bell exposed.
    drum(s, "aluminium-clad", 1.807, 3.562, 5.648, 176, bevel=0.027)
    for z, key, h in (
        (3.658, "carbon", 0.088),
        (3.901, "titanium", 0.051),
        (4.79, "smoke-metal", 0.191),
        (5.386, "alloy-wrap", 0.172),
        (5.577, "steel", 0.02),
    ):
        band(s, key, 1.812, z, h, 176)
    for j in range(48):
        a = tau * j / 48
        for z in (3.677, 4.802):
            bolt(s, "steel", a, 1.812, z, 0.016, 0.014)
        if j % 6 == 0:
            hatch(s, a, 4.314, 0.311, 0.406, 1.807, "aluminium-clad")
        if j % 3 == 0:
            rod(s, "steel", radial(a, 1.18, 3.477), radial(a, 1.701, 3.481), 0.031)
            plate(s, "titanium", a, 1.798, 5.073, 0.089, 0.321, 0.062, 0.017)
    # The image shows a small stepped extension beside the main bell.
    # Its profile and the attachment inside the skirt are estimates.
    a = -1.439
    pipe(
        s,
        "alloy-wrap",
        [radial(a, 1.301, 3.49), radial(a, 1.313, 3.169), radial(a, 1.45, 2.829), radial(a, 1.451, 1.796)],
        0.124,
        24,
    )
    tip = radial(a, 1.45, 1.351)
    turn(
        s,
        "engine-alloy",
        [
            (0.16, 0.113),
            (0.199, 0.012),
            (0.223, 0),
            (0.215, 0.061),
            (0.131, 0.427),
            (0.146, 0.481),
            (0.128, 0.523),
        ],
        48,
        tip,
    )
    drum(s, "shadow", 0.18, 0.081, 0.116, 48, tip)
    for z in (1.844, 2.531):
        ring(s, "rim", 0.131, z - 1.351, 0.019, 48, 8, tip)
    rod(s, "titanium", radial(a, 1.456, 2.51), radial(a, 1.665, 3.491), 0.028, 12)
    finish(s, "short-metal-cuff", first)
    return first


def study_m2(root):
    single_bell_lower(root)
    short_nine_shell(root)
