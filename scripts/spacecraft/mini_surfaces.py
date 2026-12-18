"""Beam-steering reflectors, perimeter shields and mounting arms of the Gen2 broadband chassis."""


def mini_bowl(parent):
    s = skin()
    # The feed, dish, rolled edge, radial back ribs and clipped rectangular tray are separate surfaces.
    contour = [(0.333 * t, -0.092 * t * t) for t in circle(0, 1, 26)]
    turn(s, "nadir-damper", contour + [(r, z + 0.011) for r, z in contour[::-1]], 112)
    ring(s, "black-screw", 0.334, -0.088, 0.006, 112, 10)
    drum(s, "black-rail", 0.09, -0.014, 0.057, 72, bevel=0.006)
    drum(s, "graphite", 0.056, -0.087, -0.013, 64, bevel=0.003)
    drum(s, "black-screw", 0.034, -0.122, -0.084, 56)
    turn(
        s,
        "nadir-damper",
        [
            (0.024, -0.1),
            (0.074, -0.139),
            (0.097, -0.142),
            (0.099, -0.15),
            (0.096, -0.154),
            (0.068, -0.15),
            (0.019, -0.131),
            (0, -0.131),
        ],
        72,
    )
    for i in range(12):
        a = tau * i / 12
        drum(s, "black-screw", 0.008, -0.023, 0.017, 10, radial(a, 0.074, 0))
        rod(s, "shield-edge", radial(a, 0.056, 0.041), radial(a, 0.176, -0.01), 0.006)
        rod(s, "graphite", radial(a, 0.175, -0.009), radial(a, 0.329, -0.082), 0.005)
        if not i % 3:
            rod(s, "black-rail", radial(a, 0.049, -0.038), radial(a, 0.023, -0.116), 0.005, 10)
            box(s, "black-screw", radial(a, 0.332, -0.087), (0.048, 0.028, 0.026), a, 0.002)
    finish(s, "parabolic-face", parent)
    s = skin()
    clipped_pad(s, "low-glint", 0, 0.009, 0.079, 0.625, 0.568, 0.029, 0.102)
    clipped_pad(s, "black-rail", 0, 0.009, 0.104, 0.589, 0.524, 0.011, 0.091)
    for d in (-1, 1):
        box(s, "graphite", (d * 0.209, 0, 0.052), (0.027, 0.396, 0.069), bevel=0.005)
        for j in range(5):
            yy = (j - 2) * 0.096
            drum(s, "titanium", 0.006, 0.109, 0.118, 10, (d * 0.211, yy, 0))
            rod(s, "black-rail", (d * 0.206, yy, 0.051), (d * 0.196, yy * 0.969, -0.026), 0.009)
        for k in range(4):
            x = d * (0.051 + k * 0.063)
            box(s, "graphite", (x, 0.006, 0.117), (0.012, 0.401, 0.012), bevel=0.003)
    drum(s, "black-rail", 0.109, 0.037, 0.074, 64, bevel=0.005)
    drum(s, "black-screw", 0.082, 0.055, 0.105, 64, bevel=0.003)
    finish(s, "dish-back", parent)


def mini_boom(bus, i, tip, start, elbow):
    x, y = tip
    u, v = start
    a, b = elbow
    d = 1 if x > 0 else -1
    s = skin()
    clipped_pad(s, "black-rail", u, v, 0.109, 0.271, 0.361, 0.107, 0.036)
    clipped_pad(s, "graphite", a, b, 0.132, 0.198, 0.214, 0.102, 0.026)
    for x0, y0 in (start, elbow):
        drum(s, "graphite", 0.115, 0.156, 0.262, 56, (x0, y0, 0), 0.005)
        for k in range(3):
            ring(s, "black-screw", 0.115, 0.198 + k * 0.022, 0.004, 64, 8, (x0, y0, 0))
        drum(s, "black-rail", 0.098, 0.249, 0.275, 48, (x0, y0, 0), 0.004)
        for j in range(8):
            p = tau * j / 8
            drum(s, "titanium", 0.008, 0.273, 0.28, 10, (x0 + 0.075 * cos(p), y0 + 0.075 * sin(p), 0))
    for j in (-1, 1):
        rod(s, "graphite", (u, v + j * 0.079, 0.199), (a, b + j * 0.057, 0.239), 0.029, 10)
        rod(s, "black-rail", (a, b + j * 0.084, 0.233), (x - d * 0.213, y + j * 0.069, 0.269), 0.036, 8)
        rod(s, "black-screw", (a, b + j * 0.074, 0.197), (x - d * 0.238, y + j * 0.057, 0.28), 0.012, 12)
        pipe(
            s,
            "carbon-satin",
            [
                (u, v + j * 0.052, 0.24),
                ((u + a) * 0.5, (b + v) * 0.5 + j * 0.117, 0.298),
                (a, b + j * 0.094, 0.261),
                (x - d * 0.242, y + j * 0.11, 0.287),
            ],
            0.009,
        )
        for k in range(4):
            yy = y + (k - 1.5) * 0.065
            drum(s, "titanium", 0.0061, 0.268, 0.283, 12, (x - d * (0.223 + j * 0.021), yy, 0))
    rod(s, "graphite", (a, b - 0.142, 0.208), (a, b + 0.142, 0.208), 0.072, 48)
    for j in (-1, 1):
        rod(s, "black-screw", (a, b + j * 0.133, 0.208), (a, b + j * 0.155, 0.208), 0.057, 48)
        rod(s, "black-rail", (a, b + j * 0.151, 0.208), (a, b + j * 0.157, 0.208), 0.042, 48)
    box(s, "graphite", (x - d * 0.236, y, 0.266), (0.095, 0.25, 0.032), bevel=0.007)
    finish(s, "antenna-elbow-" + str(i), bus)


def mini_relays(bus):
    s = skin()
    clip_plate(
        s,
        "nadir-damper",
        [(-2.258, -1.265), (-1.588, -1.658), (-1.381, -1.23), (-1.376, -0.542), (-2.003, -0.542)],
        0.085,
        0.019,
        0.003,
    )
    for x, y, w, h, z in (
        (-1.612, 1.09, 0.514, 0.861, 0.061),
        (1.628, -1.188, 0.524, 0.879, 0.117),
        (1.708, 1.466, 0.67, 1.106, 0.081),
    ):
        clipped_pad(s, "nadir-damper", x, y, z, w, h, 0.017, 0.019)
        for d in (-1, 1):
            rod(
                s,
                "carbon-satin",
                (x - w * 0.416, y + d * h * 0.351, z + 0.029),
                (x + w * 0.416, y + d * h * 0.351, z + 0.029),
                0.012,
            )
            for j in (-1, 1):
                drum(
                    s,
                    "black-screw",
                    0.009,
                    z - 0.002,
                    z + 0.033,
                    14,
                    (x + j * w * 0.434, y + d * h * 0.351, 0),
                )
        for k in (-1, 1):
            rod(
                s,
                "low-glint",
                (1.297 if x > 0 else -1.297, y + k * 0.285, 0.174),
                (x, y + k * 0.284, z + 0.027),
                0.018,
                12,
            )
    finish(s, "perimeter-shields", bus)
    relays = node("dual-band-antennas", bus)
    for i, (x, y, u, v, a, b) in enumerate(
        (
            (-2.693, -1.693, -1.373, -1.101, -2.209, -1.667),
            (2.542, -1.776, 1.378, -1.418, 2.046, -1.688),
            (-2.518, 1.979, -1.387, 0.934, -2.079, 1.789),
        )
    ):
        mini_boom(bus, i, (x, y), (u, v), (a, b))
        if not i:
            master = node("first-reflector", relays)
            mini_bowl(master)
        dish = linked(master, relays, "reflector-" + str(i + 1)) if i else master
        dish.location = (x, y, 0.184)
        dish.rotation_euler.z = 0.162 if i != 1 else -0.112


def broadband_bus(root, z):
    bus = node("v2-platform", root, (0, -0.16, z))
    bus.rotation_euler.x = -pi / 2
    mini_frame(bus)
    mini_relays(bus)
    mini_optics(bus)
    mini_arrays(bus)
    return bus


def mini_broadband(root):
    broadband_bus(root, 2.535)
