"""External supports visible below the grid fins of B12."""


def b12_supports(booster):
    s = skin()
    plate(s, "weld", 0, 4.48, 64.58, 0.971, 1.488, 0.131, 0.058)
    plate(s, "engine-alloy", 0, 4.542, 64.578, 0.735, 1.329, 0.093, 0.039)
    for d in (-1, 1):
        for z in circle(64.012, 65.183, 8):
            bolt(s, "steel", 0, 4.58, z, 0.032, 0.043, d * 0.3, 8)
        web = []
        for z, r, h in [(63.994, 4.66, 0.136), (64.517, 5.028, 0.123), (64.77, 5.221, 0.081)]:
            web.append(
                [(d * h + u, -v, z) for u, v in ((-0.047, r), (0.047, r), (0.047, 4.571), (-0.047, 4.571))]
            )
        loft(s, "bell-alloy", web, caps=True, smooth=False)
    for r, t, k, size in (
        (4.559, 4.718, "steel-C", 0.257),
        (4.697, 5.301, "titanium", 0.188),
        (5.261, 5.404, "engine-alloy", 0.21),
        (5.403, 5.438, "steel-A", 0.183),
        (5.439, 5.444, "carbon-satin", 0.124),
    ):
        bolt(s, k, 0, r, 64.798, size, t - r, 0, 28)
    for t in range(8):
        bolt(s, "rim", 0, 5.434, 64.798 + 0.152 * sin(t * pi / 4), 0.017, 0.021, 0.152 * cos(t * pi / 4))
    a = finish(s, "catch-pin-port", booster)
    linked(a, booster, "catch-pin-starboard").rotation_euler.z = pi
