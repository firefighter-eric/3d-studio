"""Exterior detail only. Pumps, gimbal links and hidden pipe runs are illustrative."""


def bell(parent, radius, length, name="engine-gimbal", vacuum=False, lining="heat"):
    gimbal = node(name, parent, (0, 0, length), articulation="gimbal")
    s = skin()
    r, h = radius, length

    # Thin double-wall nozzle with a rolled exit, throat, and a dark recess.
    def contour(t):
        return r * (1 - 0.33 * t - 0.87 * t * t + 0.46 * t**4)

    ts = circle(0, 0.94, 26)
    turn(s, "bell-alloy", [(contour(t), h * (t - 1)) for t in ts], 80)
    turn(s, lining, [(contour(t) - 0.019 * r, h * (t - 1)) for t in reversed(ts)], 80)
    drum(s, "shadow", contour(0.94), -0.062 * h, -0.057 * h, 48)
    ring(s, "rim", 0.99 * r, -0.989 * h, 0.018 * r, 80, 8)
    turn(s, "steel", [(0.979 * r, -h), (r, -h), (r, -0.989 * h)], 80)
    for j, t in enumerate(
        ([0.049, 0.18, 0.38, 0.57, 0.7, 0.84] if vacuum else [0.036, 0.29, 0.62, 0.78, 0.86])
    ):
        ring(
            s,
            "engine-alloy" if j % 2 else "steel",
            contour(t),
            h * (t - 1),
            r * (0.014 if vacuum else 0.022),
            56,
            6,
        )
    for t in (0.12, 0.215, 0.42, 0.54, 0.66, 0.73, 0.83):
        band(s, "engine-alloy", contour(t) - 0.018 * r, h * (t - 1), h * 0.004, 56)
    for a in circle(0, tau, 12 if vacuum else 8)[:-1]:
        tube(s, "steel", [radial(a, contour(t) + r * 0.008, h * (t - 1)) for t in ts[1:23:2]], r * 0.009, 6)
    drum(s, "titanium", r * 0.36, -0.11 * h, 0.04 * h, 40, bevel=0.028 * r)
    ring(s, "brass", r * 0.36, -0.065 * h, 0.032 * r, 40, 8)
    finish(s, "nozzle", gimbal)
    return gimbal


def merlin(parent, vacuum=False):
    if vacuum:
        g = bell(parent, 1.435, 2.85, vacuum=True)
        s = skin()
        turn(s, "engine-alloy", [(0.46, -0.16), (0.38, 0.24), (0.38, 0.93), (0.48, 1.05)], 64)
        for z in (0.02, 0.24, 0.29, 0.66, 0.88):
            ring(s, "steel", 0.384, z, 0.024, 56)
        for i in range(12):
            a = i * tau / 12
            rod(s, "steel", radial(a, 1.11, -1.77), radial(a, 0.52, 0.12), 0.018)
            rod(s, "titanium", radial(a, 0.41, 0.51), radial(a, 0.96, 1.06), 0.031)
            pipe(
                s,
                "engine-alloy",
                [radial(a, 0.67, 1.1), radial(a, 0.7, 0.33), radial(a, 0.48, 0.16), radial(a, 0.52, -0.23)],
                0.043,
            )
        finish(s, "vacuum-suspension", g)
        return
    g = bell(parent, 0.444, 1.18)
    s = skin()
    drum(s, "steel", 0.176, -0.06, 0.52, 36, bevel=0.018)
    for z in (0.022, 0.09, 0.14, 0.36, 0.48):
        ring(s, "engine-alloy", 0.177, z, 0.013, 36, 6)
    for side in (-1, 1):
        x, y = 0.249 * side, 0.098
        drum(s, "engine-alloy", 0.102, 0.14, 0.49, 24, (x, y, 0), 0.021)
        for z in (0.16, 0.27, 0.43):
            ring(s, "steel", 0.101, z, 0.012, 22, 6, (x, y, 0))
        pipe(
            s,
            "rim",
            [
                (x, y, 0.52),
                (x * 1.38, 0.13, 0.54),
                (x * 1.49, 0.14, 0.15),
                (0.33 * side, 0.13, -0.08),
                (0.225 * side, 0.076, -0.12),
            ],
            0.035,
        )
        pipe(
            s,
            "copper",
            [
                (0.12 * side, -0.14, 0.37),
                (0.28 * side, -0.17, 0.36),
                (0.31 * side, -0.21, 0.06),
                (0.23 * side, -0.18, -0.24),
            ],
            0.018,
            8,
        )
        rod(s, "steel", (0.32 * side, -0.21, 0.56), (0.18 * side, -0.14, 0.09), 0.032)
    # Gas generator exhaust tube and heat-discoloured lip next to each bell.
    pipe(
        s,
        "titanium",
        [(0.12, 0.12, 0.36), (0.04, 0.24, 0.34), (0, 0.33, 0.12), (0, 0.356, -0.24), (0, 0.4, -0.54)],
        0.069,
        16,
    )
    turn(s, "heat", [(0.06, -0.48), (0.06, -0.59), (0.078, -0.59), (0.078, -0.44)], 24, (0, 0.4, 0))
    drum(s, "shadow", 0.061, -0.54, -0.53, 18, (0, 0.4, 0))
    for i in range(4):
        a = i * pi / 2 + 0.25
        pipe(
            s,
            "titanium",
            [radial(a, 0.2, 0.51), radial(a, 0.285, 0.15), radial(a, 0.262, -0.18), radial(a, 0.31, -0.46)],
            0.016,
            8,
        )
    finish(s, "feed-and-jacket", g)


def motors(parent, name, layout, master=None):
    array = node(name, parent, engineCount=len(layout))
    for i, (location, az) in enumerate(layout):
        label = name + "-" + str(i + 1).zfill(2)
        if not i:
            if master is None:
                master = node(label, array)
                merlin(master)
            else:
                master.parent = array
                master["part"] = label
            engine = master
        else:
            engine = linked(master, array, label)
        engine.location = location
        engine.rotation_euler.z = az
    return array
