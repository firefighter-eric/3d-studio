"""Folding short legs of the low- and high-altitude hop prototypes."""


def short_legs(parent, skirt=0.68, stowed=False):
    pivot = skirt + 0.731
    length = 1.411 if stowed else pivot
    anchors = skin()
    for i in range(6):
        a = tau * i / 6
        # A fixed yoke and a separate swinging contact assembly.
        plate(anchors, "steel", a, 4.164, pivot, 0.773, 0.543, 0.581, 0.062)
        for d in (-1, 1):
            plate(anchors, "bell-alloy", a, 3.924, pivot, 0.092, 0.342, 0.596, 0.039, d * 0.321)
            brace(
                anchors,
                "engine-alloy",
                radial(a, 3.735, pivot - 0.017, d * 0.314),
                radial(a, 4.311, pivot + 0.602, d * 0.35),
                0.092,
                0.156,
                a,
            )
        axle(anchors, a, 3.718, pivot, 0.792, 0.133)
        s = skin()
        rod(s, "titanium", (0, 0, -0.287), (0, 0, 0.085), 0.218, 40)
        for lo, hi, r, key in (
            (-0.322, -0.223, 0.245, "steel"),
            (-0.613, -0.309, 0.206, "mill-steel"),
            (-0.719, -0.601, 0.231, "bell-alloy"),
            (-0.93, -0.698, 0.186, "rim"),
            (-0.984, -0.903, 0.214, "steel"),
        ):
            drum(s, key, r, lo, hi, 48, bevel=0.014)
        drum(s, "brushed-steel", 0.161, -length + 0.129, -0.973, 44, bevel=0.023)
        for j in range(8):
            t = j * tau / 8
            rod(s, "steel", radial(t, 0.172, -length + 0.147), radial(t, 0.172, -0.979), 0.019, 9)
            rod(s, "titanium", radial(t, 0.211, -0.591), radial(t, 0.211, -0.313), 0.021, 9)
        turn(
            s,
            "bell-alloy",
            [
                (0.048, -length + 0.081),
                (0.31, -length + 0.079),
                (0.295, -length + 0.119),
                (0.2, -length + 0.151),
                (0.164, -length + 0.194),
            ],
            64,
        )
        drum(s, "titanium", 0.346, -length, -length + 0.09, 72, bevel=0.021)
        for j in range(16):
            t = j * tau / 16
            drum(s, "steel", 0.024, -length + 0.074, -length + 0.132, 6, radial(t, 0.296, 0))
        leg = finish(
            s, "landing-strut-" + str(i + 1), parent, radial(a, 3.718, pivot), a, articulation="stow"
        )
        if stowed:
            leg.rotation_euler.x = pi
    finish(anchors, "six-yokes", parent)
