"""V3 optical benches. Two triples, each with three ringed apertures.
The internal baffles, canted mounts and cable harness are visual estimates.
"""


def optical_case(head):
    s = skin()
    drum(s, "v3-carbon", 0.102, -0.072, 0.116, 72, bevel=0.014)
    for height, r, h, key in (
        (-0.052, 0.109, 0.023, "v3-rail"),
        (0.063, 0.107, 0.018, "v3-rail"),
        (0.105, 0.091, 0.079, "v3-coating"),
    ):
        drum(s, key, r, height, height + h, 80, bevel=0.004)
    for i in range(15):
        a = i * tau / 15
        box(s, "v3-trim", radial(a, 0.101, 0.019), (0.016, 0.009, 0.087), a, 0.002)
        drum(s, "steel", 0.0057, 0.117, 0.121, 10, radial(a, 0.095, 0))
    # A hollow outer stop, unobstructed centre and recessed curved lens.
    turn(
        s,
        "v3-billet",
        [
            (0.082, 0.168),
            (0.093, 0.172),
            (0.093, 0.19),
            (0.084, 0.208),
            (0.082, 0.298),
            (0.079, 0.305),
            (0.067, 0.305),
            (0.064, 0.286),
            (0.064, 0.17),
            (0.082, 0.168),
        ],
        88,
    )
    turn(
        s,
        "v3-coating",
        [(0.066, 0.177), (0.066, 0.297), (0.061, 0.297), (0.057, 0.259), (0.055, 0.21), (0.066, 0.177)],
        76,
    )
    for j in range(5):
        ring(s, "v3-carbon", 0.062, 0.223 + 0.013 * j, 0.0051, 64, 8)
    for j in range(3):
        ring(s, "v3-trim", 0.083, 0.212 + j * 0.029, 0.004, 72, 8)
    for i in range(12):
        drum(s, "v3-trim", 0.0038, 0.302, 0.308, 12, radial(i * tau / 12, 0.0735, 0))
    turn(s, "laser-sapphire", [(r, 0.243 - 0.018 * (r / 0.058) ** 2) for r in circle(0.058, 0, 19)], 84)
    ring(s, "laser-band", 0.047, 0.229, 0.0015, 64, 8)
    drum(s, "v3-billet", 0.019, -0.112, -0.065, 24, bevel=0.003)
    finish(s, "optical-barrel", head)
    s = skin()
    for d in (-1, 1):
        x = 0.11 * d
        rod(s, "v3-trim", (0.097 * d, 0, 0.033), (0.128 * d, 0, 0.033), 0.037, 40)
        rod(s, "v3-billet", (0.127 * d, 0, 0.033), (0.133 * d, 0, 0.033), 0.027, 40)
        rod(s, "v3-coating", (0.132 * d, 0, 0.033), (0.137 * d, 0, 0.033), 0.011, 8)
        box(s, "v3-rail", (x, 0.083, 0.033), (0.018, 0.18, 0.047), bevel=0.007)
        rod(s, "v3-trim", (x, 0.041, 0.033), (x, 0.147, -0.036), 0.013, 12)
        box(s, "v3-coating", (x, 0.148, 0.033), (0.066, 0.057, 0.091), bevel=0.008)
    box(s, "v3-carbon", (0, 0.187, 0.034), (0.306, 0.043, 0.119), bevel=0.009)
    finish(s, "optical-fork", head)


def covered_modules(bus):
    # Clipped shields flanking the two optical benches. The lower end has
    # one open bay, as in the company rotation sequence.
    g = node("end-modules", bus)
    for j, (x, d) in enumerate(
        ((-1.096, 1), (-0.703, 1), (0.713, 1), (1.113, 1), (-0.861, -1), (0.565, -1), (1.056, -1))
    ):
        s = skin()
        drum(s, "v3-coating", 0.151, -0.14, 0.035, 80, bevel=0.014)
        ring(s, "v3-rail", 0.148, -0.068, 0.008, 68, 8)
        ring(s, "v3-trim", 0.148, -0.018, 0.008, 68, 8)
        for i in range(8):
            a = i * tau / 8
            y = 0.153
            box(s, "v3-trim", radial(a, y, -0.044), (0.044, 0.016, 0.083), a, 0.004)
            bolt(s, "v3-billet", a, 0.149, -0.041, 0.007, 0.023, 0, 8)
        for t in (-1, 1):
            box(s, "v3-rail", (t * 0.109, -0.172, -0.062), (0.038, 0.201, 0.105), bevel=0.006)
            rod(s, "v3-billet", (t * 0.11, -0.198, -0.084), (t * 0.146, 0.072, 0.036), 0.014, 16)
        w = 0.352 if d > 0 else 0.397
        clipped_pad(s, "v3-trim", 0, 0, 0.032, w, 0.391, 0.029, 0.081)
        clipped_pad(s, "v3-albedo", 0, 0, 0.06, w - 0.011, 0.385, 0.006, 0.082)
        for t in (-1, 1):
            for u in (-1, 1):
                drum(s, "v3-rail", 0.006, 0.065, 0.069, 12, (t * 0.133, u * 0.133, 0))
        finish(s, "shield-pod-" + str(j + 1), g, (x, d * 2.69, -0.067), pi if d < 0 else 0)


def optical_assortment(bus):
    g = node("space-lasers", bus)
    for d in (-1, 1):
        s = skin()
        box(s, "v3-carbon", (0, 2.526, -0.169), (2.532, 0.074, 0.182), bevel=0.013)
        box(s, "v3-rail", (0, 2.767, -0.185), (1.076, 0.065, 0.084), bevel=0.008)
        for t in (-1, 1):
            for x in (0.137, 0.468):
                rod(s, "v3-billet", (t * x, 2.48, -0.096), (t * (x - 0.061), 2.79, -0.188), 0.022, 14)
                rod(s, "v3-trim", (t * x, 2.532, -0.197), (t * (x - 0.061), 2.756, -0.237), 0.014, 10)
            rod(s, "v3-billet", (t * 0.443, 2.724, -0.169), (t * 0.021, 2.687, 0.131), 0.016, 12)
            for j in range(3):
                x = t * (0.275 + j * 0.072)
                pipe(
                    s,
                    "seal",
                    [
                        (x, 2.486, -0.227),
                        (x, 2.674, -0.282),
                        (x - 0.051 * t, 2.789, -0.264),
                        (x - 0.043 * t, 2.76, -0.208),
                    ],
                    0.009,
                )
        finish(s, "triple-support", bus, az=0 if d > 0 else pi)
        for k in (-1, 0, 1):
            if d == -1 and k == -1:
                head = node("optical-terminal-1", g)
                template = head
                optical_case(head)
            else:
                head = linked(template, g, "optical-terminal-" + str((2 if d < 0 else 5) + k))
            head.location = (k * 0.327, d * (2.853 - 0.11 * abs(k)), -0.015)
            head.rotation_euler.x = -pi / 2
            head.rotation_euler.z = (pi if d < 0 else 0) - d * k * 0.486


def service_tab(bus):
    # Offset side plate and small pin fixtures on the port edge.
    s = skin()
    for t in (-1, 1):
        for z in (-0.009, 0.071):
            rod(s, "v3-rail", (-1.248, -0.959 + t * 0.209, z), (-1.716, -0.959 + t * 0.222, 0.096), 0.012, 14)
        rod(s, "v3-trim", (-1.351, -0.953 + t * 0.237, 0.078), (-1.351, -0.93 + t * 0.21, -0.147), 0.039, 28)
    clipped_pad(s, "v3-rail", -1.909, -0.961, 0.083, 1.079, 0.62, 0.031, 0.018)
    for x, w in ((-1.726, 0.687), (-2.262, 0.353)):
        clipped_pad(s, "v3-foil", x, -0.961, 0.111, w, 0.61, 0.007, 0.014)
        for d in (-1, 1):
            for k in range(6):
                drum(
                    s,
                    "v3-rail",
                    0.004,
                    0.116,
                    0.12,
                    12,
                    (x + (k - 2.5) * (w - 0.05) / 5, -0.961 + d * 0.29, 0),
                )
    for d in (-1, 1):
        box(s, "v3-billet", (-2.277, -0.961 + d * 0.226, 0.12), (0.219, 0.019, 0.013), bevel=0.003)
    finish(s, "service-tab", bus)


def terabit_satellite(root):
    bus = node("terabit-platform", root, (0, 0, 3.16))
    bus.rotation_euler.x = pi / 2
    flight_box(bus)
    terabit_apertures(bus)
    service_tab(bus)
    covered_modules(bus)
    optical_assortment(bus)
    terabit_relays(bus)
    banded_arrays(bus)
