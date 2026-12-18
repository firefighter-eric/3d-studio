"""Skins and separate shell halves in the 2010 Future Vehicles illustration."""


def crest_x(root, r, z, count):
    # Rotate the longitudinal split away from the lettering so the complete
    # stencil rides on its own shell half in the display's separation pose.
    for half in root.children:
        if not half["part"].startswith("fairing-"):
            continue
        a = 0 if half["part"] == "fairing-left" else pi
        ink = skin()
        scale = 2.431 if count == 1 else 2.126
        rad = (r + 0.015) / scale
        falcon_crest(ink, a, rad, 0, "pearl-skin", "red", crest_only=True)
        for i in range(count):
            dx = (i - (count - 1) / 2) * 0.897
            # One outline avoids a coplanar intersection at the centre of X.
            decal(
                ink,
                "carbon",
                a,
                rad + 0.002,
                0,
                [
                    (dx + x, y - 0.643)
                    for x, y in (
                        (-0.415, -0.249),
                        (-0.135, -0.249),
                        (0, -0.126),
                        (0.135, -0.249),
                        (0.415, -0.249),
                        (0.144, 0),
                        (0.411, 0.249),
                        (0.112, 0.249),
                        (0, 0.143),
                        (-0.112, 0.249),
                        (-0.411, 0.249),
                        (-0.144, 0),
                    )
                ],
            )
        ink["v"] = [(x * scale, y * scale, z + v * scale) for x, y, v in ink["v"]]
        finish(ink, "falcon-crest-" + str(count), half)


def future_upper(root, r, split, vent, start, emblem, flange, exitr, exith):
    upper = node("second-stage", root)
    concept_nozzle(node("display-vacuum", upper, (0, 0, split + 0.123 - exith)), exitr, exith, True)
    s = skin()
    drum(s, "carbon", r - 0.087, split + 0.123, split + 0.705, 152, bevel=0.055)
    turn(
        s,
        "pearl-skin",
        [
            (r - 0.129, split + 0.67),
            (r - 0.128, split + 0.05),
            (r - 0.096, split + 0.022),
            (r - 0.033, split + 0.022),
            (r, split + 0.059),
            (r, split + 0.12),
            (r, start - 0.061),
            (r - 0.024, start - 0.002),
            (r - 0.366, start + 0.034),
            (r * 0.724, start + 0.216),
            (r * 0.342, start + 0.497),
            (0, start + 0.541),
        ],
        176,
    )
    for z in (split + 0.099, vent, flange):
        band(s, "smoke-metal", r + 0.002, z, 0.06, 176)
        band(s, "enamel", r + 0.005, z + 0.041, 0.015, 176)
    band(s, "carbon-satin", r + 0.007, flange, 0.231, 176)
    if emblem is not None:
        for a in (0, pi):
            flag(s, a, r + 0.012, emblem, r * 0.998)
    for a in (1.48, 4.59):
        hatch(s, a, flange - 0.891, 0.412, 0.566, r, "ivory")
        plate(s, "pearl-skin", a, r, (flange + split) / 2, 0.145, flange - split - 0.402, 0.126, 0.055)
        for i in range(9):
            plate(
                s,
                "pearl-seam",
                a,
                r + 0.043,
                split + 0.41 + (flange - split - 0.821) * i / 8,
                0.164,
                0.051,
                0.068,
                0.009,
            )
        for b in (a + 0.211, a - 0.211):
            bolt(s, "carbon", b, r, vent + 0.476, 0.116, 0.013, 0, 36)
            bolt(s, "steel", b, r + 0.013, vent + 0.476, 0.079, 0.027, 0, 28)
    for a in circle(0, tau, 32)[:-1]:
        rod(s, "titanium", radial(a, 0.583 * exitr, split + 0.113), radial(a, r - 0.11, split + 0.107), 0.032)
        bolt(s, "steel", a, r + 0.007, flange, 0.027, 0.019)
    turn(
        s,
        "carbon-satin",
        [
            (r * 0.639, start + 0.218),
            (r * 0.644, start + 0.218),
            (r * 0.447, start + 1.02),
            (r * 0.404, start + 1.02),
            (r * 0.614, start + 0.214),
        ],
        120,
    )
    ring(s, "brass", r * 0.428, start + 1.028, 0.049, 112)
    finish(s, "flag-and-adapter" if emblem is not None else "short-adapter", upper)
    return upper


def tapered_shell(root):
    # Straight barrel between the two changes of diameter. The original
    # illustration has a break at each of the two slopes above the crown.
    future_upper(root, 3, 48.066, 50.454, 65.979, 58.493, 64.628, 2.362, 6.253)
    profile = [
        (2.987, 65.99),
        (3.046, 66.082),
        (3.118, 66.254),
        (4.933, 69.132),
        (4.994, 69.286),
        (5, 69.414),
        (5, 83.367),
        (4.978, 83.637),
        (4.926, 83.896),
        (3.649, 88.137),
        (3.51, 88.411),
        (1.195, 92.513),
        (0.937, 92.918),
    ]
    profile.extend((0.937 * cos(t), 92.918 + 0.882 * sin(t)) for t in circle(0, pi / 2, 24)[1:])
    payload_shell(root, profile, 0.089, -0.861, paint="pearl-skin", locks=24)
    for half in root.children:
        if not half["part"].startswith("fairing-"):
            continue
        s = skin()
        a = -0.861 if half["part"] == "fairing-left" else pi - 0.861
        arch = (a + 0.0024, a + pi - 0.0024)
        turn(s, "smoke-metal", [(r + 0.009, z) for r, z in profile[:6]], 112, arc=arch)
        for z, r in ((69.495, 5), (83.392, 5), (88.229, 3.616), (92.91, 0.949)):
            band(s, "smoke-metal", r + 0.014, z, 0.072, 116, arch)
        for b in (a + 0.163, a + pi - 0.17):
            for z in (70.091, 81.635):
                hatch(s, b, z, 0.56, 0.379, 5, "ivory")
        finish(s, "two-slope-trim", half)
    crest_x(root, 5, 77.706, 1)


def falcon_x(root):
    first = six_metre_lower(root)
    quartet(first)
    tapered_shell(root)
