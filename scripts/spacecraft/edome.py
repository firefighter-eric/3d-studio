"""First EDOME as transported in June 2022, with the reverse from the July photograph."""


def edome_hatch(parent):
    # Curved witness marks surround a circular bolted blank. Work normal to
    # the shell at each radius so hardware near the sides does not float.
    s = skin()

    def witness(t, wide, h):
        x = wide * cos(t)
        return radial(x / 4.5, 4.507, h * sin(t))

    for j in range(36):
        t = tau * j / 36
        x, y, z = witness(t, 0.818, 0.649)
        a = 0.818 * cos(t) / 4.5
        plate(s, "test-tack", a, 4.51, z, 0.137, 0.018, 0.016, 0.005)
        if abs(sin(t)) < 0.61:
            plate(s, "stretch-join", a * 1.246, 4.511, z, 0.098, 0.024, 0.019, 0.004)
    for r, key, off in (
        (0.623, "test-weld", 4.505),
        (0.596, "test-tack", 4.535),
        (0.564, "test-alloy", 4.546),
    ):
        bolt(s, key, 0, 4.433, 0, r, off - 4.433, n=96)
    bolt(s, "test-grey", 0, 4.546, 0, 0.551, 0.007, n=96)
    bolt(s, "test-rolled", 0, 4.553, 0, 0.534, 0.012, n=96)
    for j in range(36):
        a = tau * j / 36
        x = 0.497 * cos(a)
        z = 0.497 * sin(a)
        bolt(s, "test-weld", 0, 4.562, z, 0.019, 0.011, x, 14)
        bolt(s, "bell-alloy", 0, 4.573, z, 0.013, 0.008, x, 6)
    for i in range(-2, 3):
        for j in range(-4, 5):
            x = 0.126 * i
            h = 0.093 * j
            if x * x + h * h < 0.409**2:
                bolt(s, "test-tack", 0, 4.561, h, 0.012, 0.01, x, 9)
    for d in (-1, 1):
        for j in range(4):
            bolt(s, "test-weld", d * 0.226, 4.485, 0.08 * j - 0.577, 0.016, 0.032, n=8)
    # Blue-bordered inspection tag. The small print cannot be resolved.
    plate(s, "test-blue", 0.383, 4.506, 0.263, 0.321, 0.291, 0.016, 0.006)
    plate(s, "ivory", 0.383, 4.517, 0.263, 0.237, 0.203, 0.008, 0.002)
    for j in range(5):
        plate(s, "seam", 0.383, 4.521, 0.204 + 0.03 * j, 0.179 if j % 2 else 0.119, 0.009, 0.004, 0.001)
    finish(s, "edome-cover", parent, (0, 0, 4.544), 1.3 * pi)


def edome_skin(tank):
    proof_wall(tank, "edome", [0, 1.829, 3.658, 5.386, 7.214, 9.04], [1.753, 1.206, 1.753, 1.206, 1.753])
    s = skin()
    # Rolled return lips and the exposed interior up to the nearest dome joint.
    for base, edge in ((0, 2.711), (5.824, 9.04)):
        turn(s, "test-grey", [(4.494, edge), (4.477, edge), (4.477, base), (4.494, base)], 192, smooth=False)
    for level in (8.989, 5.841, 5.788, 5.484, 5.369, 2.643, 2.573, 0.016):
        ring(s, "stretch-join" if level in (5.841, 5.484) else "test-weld", 4.501, level, 0.014, 192)
    for h in (5.439, 5.821):
        band(s, "stretch-bead", 4.505, h, 0.053, 224)
        ring(s, "test-alloy", 4.505, h + 0.022, 0.009, 192)
    ring(s, "stretch-silver", 4.491, 9.028, 0.012, 216)
    for j in (0, 50):
        a = tau * j / 100
        for i in range(7):
            h = 8.918 - 1.354 * i
            plate(s, "test-weld", a, 4.501, h, 0.091, 0.164, 0.046, 0.012)
            plate(s, "stand-edge", a, 4.548, h, 0.069, 0.125, 0.093, 0.011)
            plate(s, "engine-alloy", a, 4.599, h, 0.043, 0.087, 0.019, 0.005)
            for side in (-1, 1):
                bolt(s, "steel", a, 4.589, h + side * 0.042, 0.009, 0.021, n=7)
        for h in (5.397, 3.643):
            plate(s, "steel", a, 4.507, h, 0.109, 0.135, 0.046, 0.009)
    for h in (2.718, 5.846):
        for j in range(2):
            z = h + 0.057 * j
            for k in range(13):
                for dx in (-0.037, 0.037):
                    bolt(s, "test-weld", 1.206, 4.49, z + 0.061 * k, 0.013, 0.023, dx, 9)
    for j in range(24):
        for dx in (-0.037, 0.037):
            bolt(s, "test-weld", 1.753, 4.491, 3.744 + 0.067 * j, 0.014, 0.022, dx, 9)
    # A second blue tag is visible above the double equator joint in the transfer film.
    plate(s, "navy", 1.81, 4.509, 6.281, 0.329, 0.284, 0.026, 0.006)
    plate(s, "ceramic-white", 1.81, 4.525, 6.281, 0.249, 0.193, 0.009, 0.002)
    for i in range(4):
        plate(s, "seam", 1.81, 4.531, 6.226 + 0.033 * i, 0.174, 0.013, 0.004, 0.001)
    # The double row of tabs at the weld and the small points flanking the port.
    for i in range(18):
        a = pi + tau * (i + 0.5) / 18
        plate(s, "test-weld", a, 4.51, 3.723, 0.129, 0.123, 0.041, 0.009)
        plate(s, "test-grey", a, 4.554, 3.719, 0.079, 0.091, 0.081, 0.009)
        for x in (-0.031, 0.031):
            bolt(s, "titanium", a, 4.583, 3.731, 0.014, 0.037, x, 6)
        if abs(a - 1.3 * pi) > 0.34:
            for j in range(2):
                for x in (-0.042, 0.042):
                    bolt(s, "test-tack", a, 4.488, 4.023 + j * 0.066, 0.016, 0.024, x, 8)
    finish(s, "edome-bands", tank)
    belt = node("edome-spot-belt", tank)
    s = skin()
    for i in range(5):
        a = i * tau / 150
        for h in (5.325, 5.728):
            bolt(s, "stretch-join", a, 4.494, h, 0.012, 0.022, n=7)
    for h in (5.551, 5.613, 5.68, 5.761, 2.862, 2.973):
        bolt(s, "test-weld", 0, 4.493, h, 0.015, 0.024, 0.059, 7)
    strip = finish(s, "edome-spots-1", belt, az=0.037)
    for i in range(1, 30):
        linked(strip, belt, "edome-spots-" + str(i + 1)).rotation_euler.z = 0.037 + i * tau / 30


def edome(root):
    edome_stand(root)
    tank = node("edome-tank", root, (0, 0, 5.34))
    edome_skin(tank)
    edome_ribs(tank, "edome", 0, 2.676, 100, -0.0314)
    edome_hatch(tank)
    elliptical_head(tank, "edome-lower", 2.698, 2.45, False, 0.484)
    elliptical_head(tank, "edome-upper", 5.82, 2.45, True, 0.486, True)
