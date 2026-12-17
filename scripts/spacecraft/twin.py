"""Parallel-core concepts shown in the September 2005 Falcon line-up."""


def auxiliary_cap(booster):
    s = skin()
    turn(s, "cobalt", [(1.811, 27.934), (1.83, 27.981), (1.83, 29.018), (1.801, 29.076)], 176)
    band(s, "blue-collar", 1.833, 28.153, 0.033, 176)
    band(s, "carbon-satin", 1.834, 28.982, 0.041, 176)
    profile = [(1.784, 28.993), (1.826, 29.032), (1.83, 29.098)]
    for a in circle(0, pi / 2, 55)[1:]:
        profile.append((1.83 * cos(a) * (1 - 0.212 * sin(a) ** 2), 29.098 + 3.902 * sin(a)))
    turn(s, "aluminium", profile, 160)
    ring(s, "rim", 1.829, 29.112, 0.011, 128, 8)
    for j in range(24):
        a = tau * j / 24
        bolt(s, "steel", a, 1.83, 29.062, 0.014, 0.009)
        if j % 6 == 0:
            tube(s, "rim", [radial(a, r, z) for r, z in profile[2:-5]], 0.005, 6)
    finish(s, "spun-auxiliary-nose", booster)


def archive_link(part, side, inboard):
    # Separate mating clevises with a small running gap. Both spacings are
    # inferred from the single published elevation, not engineering hardware.
    a = side * pi / 2 if inboard else -side * pi / 2
    s = skin()
    for z in (3.707, 27.102):
        for d in (-1, 1):
            x = d * 0.432
            plate(s, "carbon-satin", a, 1.789, z, 0.293, 0.71, 0.178, 0.047, x)
            plate(s, "titanium", a, 1.926, z, 0.247, 0.316, 0.221, 0.041, x)
            for v in (-1, 1):
                bolt(s, "steel", a, 1.872, z + 0.264 * v, 0.028, 0.031, x)
                rod(
                    s,
                    "engine-alloy",
                    radial(a, 1.868, z + v * 0.291, x),
                    radial(a, 1.989, z + v * 0.071, x),
                    0.042,
                    14,
                )
            rod(s, "steel", radial(a, 1.987, z, x), radial(a, 2.046, z, x), 0.112, 36)
            if inboard:
                rod(s, "brass", radial(a, 2.046, z, x), radial(a, 2.108, z, x), 0.056, 24)
            else:
                rod(s, "carbon", radial(a, 2.045, z, x), radial(a, 2.047, z, x), 0.067, 24)
            for j in range(8):
                t = tau * j / 8
                bolt(s, "steel", a, 2.034, z + 0.124 * cos(t), 0.011, 0.009, x + 0.088 * sin(t))
        rod(s, "engine-alloy", radial(a, 1.918, z, -0.439), radial(a, 1.918, z, 0.439), 0.048, 18)
    finish(s, "center-attachment" if inboard else "outboard-receiver", part)


def legacy_straps(root, nine=False):
    first = nine_wide(root)
    donor = next(n for n in first.children if n["part"] == "cobalt-tank-and-skirt")
    five = None
    for direction, label in ((-1, "left"), (1, "right")):
        auxiliary = node("side-booster-" + label, root, (4.16 * direction, 0, 0), side=direction)
        linked(donor, auxiliary, "auxiliary-cylinder")
        auxiliary_cap(auxiliary)
        archive_link(first, direction, True)
        archive_link(auxiliary, direction, False)
        if nine:
            # Every side core carries its own square frame, including the
            # corner rails. Linked parts keep the three engine sets editable.
            for name in ("merlin-1b", "nine-engine-rail"):
                part = next(n for n in first.children if n["part"] == name)
                linked(part, auxiliary, name)
            continue
        layout = [(origin, 0)] + [
            (radial(a, 1.292, 0), a + pi) for a in [pi / 4 + i * pi / 2 for i in range(4)]
        ]
        if five is None:
            master = merlin_b(auxiliary)
            pivot = next(n for n in master.children if n["part"] == "engine-gimbal")
            s = skin()
            for d in (-1, 1):
                shaft = (d * 0.328, -0.316, 1.039)
                rod(s, "engine-alloy", (d * 0.181, -0.181, 1.039), shaft, 0.034, 16)
                rod(s, "steel", (d * 0.325, -0.316, 0.999), (d * 0.325, -0.316, 1.082), 0.044, 18)
                rod(s, "brass", (d * 0.325, -0.316, 0.991), (d * 0.325, -0.316, 0.999), 0.026, 8)
            finish(s, "outboard-pivot-clevis", pivot)
            five = motors(auxiliary, "merlin-1b", layout, master)
        else:
            linked(five, auxiliary, "merlin-1b")


def nine_s5(root):
    legacy_straps(root)


def nine_s9(root):
    legacy_straps(root, nine=True)
