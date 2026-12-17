"""Block 5 three-core stack. Inboard and outboard lugs stay on their respective cores."""


def side_nose(parent, label, sign):
    s = skin()
    profile = [(1.832, 42.61), (1.855, 42.64), (1.855, 42.77)]
    # Smooth tangent at the skirt. The last frustum is closed by a rounded cap.
    for a in circle(0, pi / 2, 64)[1:]:
        profile.append((1.855 * cos(a) * (1 - 0.36 * sin(a) ** 2), 42.77 + 5.03 * sin(a)))
    turn(s, "enamel", profile, 160)
    for z in (42.67, 43.06, 44.42, 46.43, 47.71):
        for (r1, z1), (r2, z2) in zip(profile, profile[1:]):
            if z1 <= z < z2:
                r = r1 + (r2 - r1) * (z - z1) / (z2 - z1)
                ring(s, "ivory", r, z, 0.009 if z > 43 else 0.015, 144, 6)
                break
    for i in range(36):
        a = i * tau / 36
        bolt(s, "titanium", a, 1.854, 42.745, 0.013, 0.009)
        if i % 6 == 0:
            plate(s, "ivory", a, 1.851, 42.78, 0.089, 0.23, 0.048, 0.012)
            bolt(s, "steel", a, 1.875, 42.85, 0.015, 0.006)
    for a in (-0.38, pi + 0.38):
        hatch(s, a, 42.18, 0.31, 0.28, 1.856, "enamel")
    finish(s, "nosecone-" + label, parent)


def release_hardware(center, side, label, sign):
    fixed, flying = skin(), skin()
    # Match the upper nose / interstage joint and the paired lower Octaweb joints.
    for z, offsets in ((42.94, (0,)), (2.61, (-0.54, 0.54))):
        top = z > 40
        color = "ivory" if top else "carbon-satin"
        for y in offsets:
            x = 1.83 if top else 1.72
            box(fixed, "carbon-satin", (sign * x, y, z), (0.28, 0.56, 0.91), bevel=0.062)
            box(flying, color, (-sign * x, y, z), (0.31, 0.62, 0.97), bevel=0.074)
            for d in (-1, 1):
                rod(
                    fixed,
                    "titanium",
                    (sign * (x - 0.08), y + d * 0.21, z + 0.89),
                    (sign * 2.104, y + d * 0.192, z),
                    0.073,
                    18,
                )
                rod(
                    flying,
                    "engine-alloy",
                    (-sign * (x - 0.06), y + d * 0.217, z - 0.91),
                    (-sign * 2.05, y + d * 0.192, z),
                    0.073,
                    18,
                )
                box(fixed, "engine-alloy", (sign * 2.05, y + d * 0.175, z), (0.377, 0.12, 0.35), bevel=0.055)
                for v in (-0.31, 0.31):
                    bolt(
                        flying,
                        "steel",
                        -sign * pi / 2,
                        x + 0.154,
                        z + v,
                        0.036,
                        0.023,
                        -sign * (y + d * 0.195),
                    )
            box(flying, "titanium", (-sign * 2.06, y, z), (0.414, 0.21, 0.321), bevel=0.052)
            # Crosspin is retained by the centre after the two forks disengage.
            rod(fixed, "steel", (sign * 2.134, y - 0.27, z), (sign * 2.134, y + 0.27, z), 0.103, 24)
            for d in (-1, 1):
                rod(
                    fixed,
                    "titanium",
                    (sign * 2.134, y + 0.263 * d, z),
                    (sign * 2.134, y + 0.305 * d, z),
                    0.089,
                    8,
                )
        if top:
            for d in (-1, 1):
                tube(
                    fixed,
                    "carbon-satin",
                    [
                        (sign * 1.743, d * 0.435, 40.19),
                        (sign * 1.844, d * 0.435, 40.63),
                        (sign * 1.857, d * 0.384, 42.38),
                        (sign * 1.9, d * 0.215, 42.83),
                    ],
                    0.074,
                )
                tube(
                    flying,
                    "ivory",
                    [
                        (-sign * 1.788, d * 0.314, 41.46),
                        (-sign * 1.892, d * 0.313, 42.43),
                        (-sign * 1.946, d * 0.164, 42.83),
                    ],
                    0.047,
                )
    finish(fixed, "side-attachments-" + label, center)
    finish(flying, "release-lug-" + label, side)


def falcon_heavy(root):
    center = node("center-core", root)
    core = booster(center, heavy=True)
    upper_stage(center)
    for sign, label in ((-1, "left"), (1, "right")):
        side = node(
            "side-booster-" + label,
            root,
            (sign * 4.25, 0, 0),
            side=sign,
            role="recoverable-side-booster",
            heightMetres=47.8,
        )
        stage = booster(side, side=True, heavy=True)
        side_nose(stage, label, sign)
        release_hardware(core, stage, label, sign)
