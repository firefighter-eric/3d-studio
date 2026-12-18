"""Unflown 2010 three-core variant. Side equipment is inferred from the elevation."""


def study_saddle(parent, a, r, mid, z, lower):
    # Two halves meet at the part line. Their bases remain on their own cores.
    s = skin()
    h = 1.521 if lower else 1.017
    w = 0.587 if lower else 0.452
    for side in (-1, 1):
        offset = side * w
        # Shoe mounting face follows the cylinder instead of floating at the edges.
        for key, b, hgt, delta in (("smoke-metal", 0.341, h, 0.018), ("pearl-skin", 0.318, h - 0.056, 0.032)):
            band(s, key, r + delta, z, hgt, 24, (a + (offset - b) / r, a + (offset + b) / r))
        start = sqrt(r * r - offset * offset) - 0.017
        face_x = mid - 0.033
        plate(s, "engine-alloy", a, start + 0.032, z, 0.34, h - 0.183, 0.14, 0.036, offset)
        for sign in (-1, 1):
            for dx in (-0.099, 0.099):
                bolt(s, "rim", a, start + 0.097, z + sign * (h * 0.5 - 0.164), 0.032, 0.027, offset + dx)
            rod(
                s,
                "steel",
                radial(a, start + 0.036, z + sign * h * 0.243, offset),
                radial(a, face_x - 0.033, z + sign * 0.062, offset),
                min(0.082, (mid - r) * 0.36),  # Fit the short web on the narrower study.
                16,
            )
        plate(s, "smoke-metal", a, face_x - 0.046, z, 0.368, 0.482, 0.098, 0.032, offset)
        plate(s, "titanium", a, face_x + 0.014, z, 0.32, 0.388, 0.036, 0.011, offset)
        rod(
            s,
            "engine-alloy",
            radial(a, mid - 0.115, z, offset - 0.266),
            radial(a, mid - 0.115, z, offset + 0.266),
            0.113,
            24,
        )
        for sign in (-1, 1):
            bolt_start = radial(a, mid - 0.115, z, offset + sign * 0.266)
            rod(s, "brass", bolt_start, radial(a, mid - 0.115, z, offset + sign * 0.281), 0.069, 8)
        rod(
            s,
            "alloy-wrap",
            radial(a, mid - 0.133, z + 0.089, offset),
            radial(a, mid - 0.133, z - 0.089, -offset),
            0.045,
            12,
        )
    finish(s, "lower-saddle" if lower else "upper-saddle", parent)


def ogive_side(parent, r, bottom, shoulder, top):
    s = skin()
    profile = [
        (r - 0.08, bottom - 0.044),
        (r + 0.014, bottom),
        (r + 0.017, bottom + 0.081),
        (r, bottom + 0.123),
        (r, shoulder),
    ]
    profile.extend(
        (r * cos(t) * (1 - 0.274 * sin(t) ** 2), shoulder + (top - shoulder) * sin(t))
        for t in circle(0, pi / 2, 45)[1:]
    )
    turn(s, "pearl-skin", profile, 152)
    band(s, "carbon-satin", r + 0.021, bottom + 0.121, 0.236, 168)
    band(s, "titanium", r + 0.008, shoulder, 0.056, 168)
    for i in range(24):
        a = i * tau / 24
        plate(s, "smoke-metal", a, r + 0.011, bottom + 0.329, 0.104, 0.209, 0.038, 0.012)
        bolt(s, "steel", a, r + 0.029, bottom + 0.354, 0.019, 0.017)
    for a in (0.268, pi + 0.268):
        hatch(s, a, (bottom + shoulder) / 2 + 0.121, 0.458, 0.393, r, "pearl-skin")
    finish(s, "side-ogive", parent)


def falcon_x_heavy(root):
    first = six_metre_lower(root)
    # The centre core's fairings face closer to the fore and aft centre lines
    # to preserve the slim channels between the three lower barrels.
    a = 0.563
    pod = scallop(first, "skirt-blister-1", a, 3, 3.517, 6.128, 1.329, 1.96, 0.549)
    for i, b in enumerate((pi - a, pi + a, -a)):
        linked(pod, first, "skirt-blister-" + str(i + 2)).rotation_euler.z = b

    pitch = 6.564
    right = node("side-booster-right", root, (pitch, 0, 0))
    for piece in first.children:
        if piece["part"] in ("aft-recess", "merlin-2", "pearl-barrel"):
            linked(piece, right, piece["part"])
    ogive_side(right, 3, 39.34, 41.026, 48.672)
    front = scallop(right, "outer-cheek", 0, 3, 3.517, 6.128, 1.387, 1.96, 0.549)
    linked(front, right, "outer-cheek-rear").rotation_euler.z = pi
    scallop(right, "outer-flank", pi / 2, 3, 3.517, 5.527, 1.568, 1.123, 0.592)
    for z, lower in ((7.085, True), (38.193, False)):
        for side in (-1, 1):
            study_saddle(first, side * pi / 2, 3, pitch / 2, z, lower)
        study_saddle(right, -pi / 2, 3, pitch / 2, z, lower)
    left = linked(right, root, "side-booster-left")
    left.location = (-pitch, 0, 0)
    left.rotation_euler.z = pi
    # Mirror the outer blister and sockets, keeping all three triangular
    # nozzle groups in the same orientation in the base view.
    for child in left.children:
        if child["part"] in ("merlin-2", "aft-recess"):
            child.rotation_euler.z = pi
    tapered_shell(root)
