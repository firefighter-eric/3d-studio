"""Four steerable backhaul reflectors. Aperture, pivots, faceplates and travel
are derived from public illustrations or estimated for the inspection pose.
"""


def v3_reflector(pivot):
    s = skin()
    # A continuous parabolic shell wraps the machined lip and returns on the back.
    bowl = [(0.439 * t, 0.142 + 0.124 * t * t) for t in circle(0, 1, 31)]
    turn(s, "v3-billet", [(r, z - 0.012) for r, z in bowl] + bowl[::-1], 128)
    turn(s, "v3-foil", [(r, z + 0.0009) for r, z in bowl[::-1]], 128)
    ring(s, "v3-trim", 0.438, 0.26, 0.009, 128, 12)
    ring(s, "polished-face", 0.44, 0.264, 0.003, 128)
    for h in (0.284, 0.422):
        ring(s, "v3-rail", h, 0.125 + 0.124 * (h / 0.439) ** 2, 0.008, 96)
    for j in range(20):
        a = tau * j / 20
        path = [radial(a, r, 0.126 + 0.124 * (r / 0.439) ** 2) for r in circle(0.106, 0.424, 15)]
        tube(s, "v3-trim", path, 0.007, 8)
        drum(s, "titanium", 0.007, 0.245, 0.25, 12, radial(a, 0.422, 0))
    drum(s, "v3-carbon", 0.135, 0.074, 0.136, 72, bevel=0.009)
    drum(s, "v3-rail", 0.111, 0.048, 0.092, 64, bevel=0.007)
    drum(s, "v3-coating", 0.046, 0.137, 0.149, 56, bevel=0.004)
    ring(s, "v3-rail", 0.054, 0.145, 0.005, 64)
    rod(s, "v3-trim", (-0.109, 0, 0), (0.109, 0, 0), 0.078, 64)
    rod(s, "v3-billet", (-0.18, 0, 0), (0.18, 0, 0), 0.038, 64)
    for d in (-1, 1):
        rod(s, "v3-carbon", (d * 0.107, 0, 0), (d * 0.119, 0, 0), 0.066, 52)
        rod(s, "steel", (d * 0.118, 0, 0), (d * 0.125, 0, 0), 0.051, 52)
        for i in range(10):
            a = tau * i / 10
            y, z = 0.055 * cos(a), 0.055 * sin(a)
            rod(s, "v3-billet", (d * 0.116, y, z), (d * 0.123, y, z), 0.0042, 6)
    finish(s, "quad-band-reflector", pivot)

    # Raised cover with clipped edges and four isolated supports.
    s = skin()
    for side in (-1, 1):
        for d in (-1, 1):
            x, y = side * 0.302, d * 0.314
            # Meet the clipped corner on the feed tray, inside its beveled edge.
            foot = (side * 0.161, d * 0.196, 0)
            rod(s, "v3-rail", (x, y, 0.256), (foot[0], foot[1], 0.346), 0.011, 14)
            drum(s, "v3-trim", 0.021, 0.33, 0.362, 28, foot, 0.002)
            drum(s, "v3-billet", 0.012, 0.367, 0.375, 24, foot, 0.001)
            drum(s, "v3-coating", 0.007, 0.374, 0.376, 6, foot)
            drum(s, "v3-carbon", 0.017, 0.247, 0.272, 24, (x, y, 0))
            drum(s, "titanium", 0.009, 0.27, 0.275, 6, (x, y, 0))
    turn(
        s,
        "v3-carbon",
        [(0.041, 0.198), (0.047, 0.211), (0.029, 0.265), (0.034, 0.334), (0.088, 0.344), (0.088, 0.356)],
        64,
    )
    ring(s, "v3-billet", 0.044, 0.205, 0.004, 48)
    drum(s, "v3-coating", 0.041, 0.212, 0.224, 48)
    clipped_pad(s, "v3-trim", 0, 0, 0.339, 0.434, 0.51, 0.027, 0.087)
    clipped_pad(s, "v3-fabric", 0, 0, 0.361, 0.422, 0.496, 0.009, 0.081)
    for d in (-1, 1):
        box(s, "v3-billet", (d * 0.205, 0, 0.37), (0.012, 0.279, 0.007), bevel=0.002)
        for j in range(5):
            drum(s, "v3-carbon", 0.005, 0.37, 0.377, 12, (d * 0.205, (j - 2) * 0.062, 0))
    finish(s, "feed-cover", pivot)


def rf_boom(bus, mount, d, offset, x, y, z):
    s = skin()
    path = []
    # The curved root wraps around the edge rail. All dimensions in bus space.
    for v in circle(0, 1, 22):
        path.append(
            (
                d * (1.27 + (x - 0.217 - 1.27) * v),
                y + offset * (1 - v) ** 2 + d * 0.046 * sin(pi * v),
                z + (-0.123 - z) * (1 - v**1.45) ** 2 + 0.076 * v * v,
            )
        )
    tube(s, "v3-billet", path, 0.035, 24)
    for t in (-1, 1):
        tube(s, "v3-trim", [(a, b + t * 0.031, c - 0.011) for a, b, c in path], 0.009, 10)
    for n in (2, 7, 16, 21):
        rod(s, "v3-trim", path[n - 1], path[n], 0.041, 24)
    p = path[0]
    box(s, "v3-carbon", p, (0.135, 0.218, 0.182), bevel=0.017)
    for side in (-1, 1):
        drum(s, "v3-billet", 0.028, p[2] + 0.083, p[2] + 0.116, 28, (p[0], p[1] + side * 0.068, 0))
        drum(s, "v3-coating", 0.016, p[2] + 0.114, p[2] + 0.12, 6, (p[0], p[1] + side * 0.068, 0))
    finish(s, "backhaul-arm", bus)

    s = skin()
    rod(s, "v3-carbon", (-d * 0.234, 0, 0), (-d * 0.183, 0, 0), 0.073, 48)
    finish(s, "dish-motor", mount)
    s = skin()
    turn(
        s,
        "v3-trim",
        [(0.061, 0.131), (0.066, 0.136), (0.066, 0.189), (0.041, 0.189), (0.041, 0.131), (0.061, 0.131)],
        64,
    )
    ring(s, "v3-billet", 0.065, 0.143, 0.004, 56)
    ring(s, "carbon-satin", 0.065, 0.18, 0.003, 56)
    bearing = finish(s, "dish-bearing", mount)
    bearing.rotation_euler.y = -d * pi / 2


def terabit_relays(bus):
    corners = node("quad-band", bus)
    for k, (d, e, x, y, z) in enumerate(
        (
            (-1, 1, 2.032, 2.033, -0.406),
            (1, 1, 2.008, 2.019, -0.411),
            (-1, -1, 2.02, -1.787, -0.426),
            (1, -1, 1.984, -1.67, -0.466),
        )
    ):
        mount = node("azimuth-seat-" + str(k + 1), corners, (d * x, y, z))
        mount.rotation_euler.y = d * 0.345
        rf_boom(bus, mount, d, (-0.109, 0.289, -0.053, 0.177)[k], x, y, z)
        if not k:
            rotor = node("rf-pitch-1", mount)
            master = rotor
            v3_reflector(master)
        else:
            rotor = linked(master, mount, "rf-pitch-" + str(k + 1))
        rotor["rfPitch"] = e * 0.502
