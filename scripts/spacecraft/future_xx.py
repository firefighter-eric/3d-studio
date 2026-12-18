"""Falcon XX as drawn on the 2010 Future Vehicles elevation.
The straight barrel is continuous across the upper stage and fairing.
"""


def xx_crown(root):
    # Unlike the two six-metre studies this shell has neither a flared
    # payload transition nor the slope break above the wide shoulder.
    profile = [(4.984, 79.144), (5.011, 79.227), (5.015, 79.296), (5, 79.39), (5, 94.207)]
    for t in circle(0, pi / 2, 61)[1:]:
        profile.append((5 * cos(t) * (1 - 0.314 * sin(t) ** 2), 94.207 + 11.293 * sin(t)))
    payload_shell(root, profile, 0.103, -0.861, paint="pearl-skin", locks=26)
    for half in root.children:
        if not half["part"].startswith("fairing-"):
            continue
        s = skin()
        a = -0.861 if half["part"] == "fairing-left" else pi - 0.861
        span = (a + 0.0026, a + pi - 0.0026)
        band(s, "carbon-satin", 5.021, 79.38, 0.254, 116, span)
        for z, r, h in ((79.608, 5.006, 0.041), (94.207, 5.012, 0.109), (94.333, 5.006, 0.016)):
            band(s, "titanium", r, z, h, 116, span)
        for b in (a + 0.201, a + pi - 0.201):
            for z in (80.338, 92.701):
                hatch(s, b, z, 0.618, 0.702, 5, "pearl-skin")
        for i in range(23):
            t = a + (i + 0.5) * pi / 23
            bolt(s, "steel", t, 5.019, 79.378, 0.022, 0.022)
        finish(s, "crown-fittings", half)
    crest_x(root, 5, 85.496, 2)


def falcon_xx(root):
    first = node("first-stage", root)
    comparison_barrel(first, 5, 3.477, 7.116, 58.483, 67.513, 3.961, 10, 34.918)
    # Dark circumferential lines are visible just below the C and above the S.
    bands = skin()
    for z in (28.984, 57.634):
        band(bands, "smoke-metal", 5.006, z, 0.094, 196)
        band(bands, "brushed-aluminium", 5.009, z + 0.063, 0.031, 196)
    finish(bands, "visible-panel-joints", first)
    layout = [(radial(a, 3.281, 0), a) for a in [pi / 6 + j * pi / 3 for j in range(6)]]
    concept_deck(first, 5, 3.477, layout, 1.515)
    # The open centre of the six-bell arrangement shows the underside of
    # the shield. The concentric plates and covers are appearance studies.
    s = skin()
    drum(s, "engine-alloy", 1.48, 3.384, 3.541, 104, bevel=0.064)
    for r, z, wire in ((1.349, 3.385, 0.019), (1.191, 3.392, 0.034), (0.547, 3.307, 0.023)):
        ring(s, "steel", r, z, wire, 104)
    drum(s, "carbon-satin", 0.602, 3.299, 3.417, 96, bevel=0.038)
    for i in range(6):
        a = i * tau / 6
        for b in (-0.189, 0.189):
            x, y, z = radial(a, 1.271, 3.357, b)
            drum(s, "brass", 0.041, 0, 0.042, 6, (x, y, z))
        rod(s, "alloy-wrap", radial(a, 0.63, 3.406), radial(a, 1.082, 3.402), 0.046, 12)
        rod(s, "titanium", radial(a, 1.446, 3.444), radial(a, 4.918, 3.506), 0.065, 12)
        for d in (2.134, 3.121, 4.493):
            plate(s, "engine-alloy", a, d, 3.424, 0.29, 0.119, 0.19, 0.029)
            for b in (-0.091, 0.091):
                drum(s, "rim", 0.024, -0.023, 0.021, 6, radial(a, d, 3.369, b))
    finish(s, "centre-belly", first)
    pod = scallop(first, "skirt-blister-1", pi / 8, 5, 3.479, 6.392, 1.45, 2.093, 0.557)
    for i in range(1, 8):
        linked(pod, first, "skirt-blister-" + str(i + 1)).rotation_euler.z = pi / 8 + i * pi / 4

    upper = future_upper(root, 5, 67.513, 69.314, 79.119, 73.124, 78.446, 3.934, 7.522)
    trim = skin()
    band(trim, "smoke-metal", 5.009, 69.314, 0.156, 192)
    band(trim, "carbon-satin", 5.011, 78.88, 0.229, 192)
    finish(trim, "short-adapter-trim", upper)
    xx_crown(root)
