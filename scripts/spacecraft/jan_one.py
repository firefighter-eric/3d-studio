"""The first short tank during its January 2020 transfer. Folded steel, heat tint and temporary ties."""


def early_chains(root):
    group = node("jan-chains", root)
    # Two alternating orientations of a common oval chain link.
    stamps = []
    for axis in range(2):
        s = skin()
        path = []
        for d in (1, -1):
            for t in circle(0, pi, 9):
                x = 0.018 * d * cos(t)
                z = d * (0.0134 + 0.018 * sin(t))
                path.append((x, 0, z) if not axis else (0, x, z))
        tube(s, "bell-alloy", path + [path[0]], 0.006, 10, False)
        stamps.append(finish(s, "jan-shackle-" + str(axis), group))
    s = skin()
    count = 0
    for p, q in [
        ((-1.724, -4.534, 3.446), (2.225, -4.387, 0.28)),
        ((1.28, -4.65, 3.343), (-0.315, -4.702, 0.287)),
        ((1.149, 4.486, 3.55), (-2.182, 4.43, 0.284)),
        ((-1.753, 4.64, 3.444), (1.11, 4.664, 0.285)),
    ]:
        a, b = Vector(p), Vector(q)
        # Run in front of the posts. Each end is shackled back to a ring on the stand.
        x = Vector((p[0], p[1], 0)).normalized()
        y = Vector((q[0], q[1], 0)).normalized()
        h = x * 4.477
        j = y * 4.556
        pipe(s, "early-plate", [(h.x, h.y, 3.964), (p[0], p[1], 3.617), p], 0.029, 12)
        pipe(s, "early-plate", [q, (q[0], q[1], 0.187), (j.x, j.y, 0.182)], 0.025, 12)
        direction = b - a
        n = int(direction.length / 0.0501) + 1
        for k in range(n):
            t = (k + 0.5) / n
            pos = a.lerp(b, t)
            rot = direction.to_track_quat("Z", "Y")
            link = stamps[count] if count < 2 else linked(stamps[k % 2], group, "jan-chain-" + str(count + 1))
            link.location = pos
            link.rotation_euler = rot.to_euler()
            count += 1
        for at in (a, b):
            rod(s, "early-brown", tuple(at - x * 0.056), tuple(at + x * 0.064), 0.035, 14)
        if p[0] > 0:
            center = a.lerp(b, 0.846)
            arm = direction.normalized()
            rod(s, "early-grip", tuple(center - arm * 0.15), tuple(center + arm * 0.15), 0.053, 16)
            rod(s, "early-grip", tuple(center), tuple(center + Vector((0.287, 0.005, 0.244))), 0.025, 14)
            rod(
                s,
                "early-hot",
                tuple(center + Vector((0.224, 0, 0.191))),
                tuple(center + Vector((0.321, 0, 0.27))),
                0.032,
                15,
            )
    finish(s, "jan-tensioners", group)


def transfer_tabs(upper):
    s = skin()
    # The orange shackles sit on little lugs welded to the rounded shoulder.
    plane = Vector((0, -3.423, 9.269))
    run = Vector((0, -0.807, -0.591))
    n = Vector((0, -0.591, 0.807))

    def pt(x, u, v):
        return tuple(plane + Vector((x, 0, 0)) + run * u + n * v)

    brace(s, "test-grey", pt(0, -0.156, -0.011), pt(0, 0.159, -0.011), 0.129, 0.056, 0, 0.008)
    angles = circle(0, -tau, 40)[:-1]
    for x in (-0.047, 0.047):
        loft(
            s,
            "early-end",
            [
                [pt(x + t, 0.015 + r * cos(a), 0.104 + r * sin(a)) for a in angles]
                for t, r in (
                    (-0.013, 0.041),
                    (-0.013, 0.079),
                    (-0.007, 0.082),
                    (0.01, 0.082),
                    (0.013, 0.079),
                    (0.013, 0.04),
                    (0.008, 0.035),
                    (-0.009, 0.035),
                    (-0.013, 0.041),
                )
            ],
            smooth=False,
        )
        brace(s, "test-weld", pt(x, -0.081, 0), pt(x, 0.001, 0.123), 0.027, 0.052, 0, 0.004)
        brace(s, "test-weld", pt(x, 0.116, 0), pt(x, 0.052, 0.109), 0.027, 0.052, 0, 0.004)
    rod(s, "early-brown", pt(-0.093, 0.015, 0.104), pt(0.086, 0.015, 0.104), 0.029, 24)
    rod(s, "early-line", pt(-0.103, 0.015, 0.104), pt(-0.071, 0.015, 0.104), 0.044, 8)
    pipe(
        s,
        "early-grip",
        [
            pt(0, 0.015, 0.104),
            pt(0.028, 0.168, 0.083),
            pt(0.056, 0.243, 0.081),
            pt(0.055, 0.218, 0.139),
            pt(0.051, 0.142, 0.128),
        ],
        0.028,
        14,
    )
    pipe(
        s,
        "early-line",
        [pt(0, 0.204, 0.106), pt(0.038, 0.27, 0.091), pt(0.052, 0.503, 0.042), pt(0.081, 0.631, 0.008)],
        0.018,
        10,
    )
    brace(s, "early-plate", pt(0.038, 0.33, 0.087), pt(0.065, 0.533, 0.041), 0.061, 0.052, 0, 0.008)
    lugs = node("jan-lugs", upper)
    first = finish(s, "jan-hook-1", lugs, az=-0.656)
    for j, a in enumerate((0.464, 1.512, 2.485, 3.605, 4.653)):
        linked(first, lugs, "jan-hook-" + str(j + 2)).rotation_euler.z = a


def first_january_top(upper):
    shoulder = [
        (4.487, 7.709),
        (4.451, 7.931),
        (4.386, 8.151),
        (4.259, 8.459),
        (4.097, 8.701),
        (3.928, 8.888),
        (3.719, 9.062),
        (3.435, 9.257),
        (3.157, 9.438),
    ]
    cone = [shoulder[-1], (2.665, 9.775), (2.392, 9.963), (1.983, 10.254), (1.587, 10.508)]
    crown = [
        cone[-1],
        (1.391, 10.626),
        (1.169, 10.725),
        (0.912, 10.805),
        (0.662, 10.87),
        (0.392, 10.917),
        (0.19, 10.936),
        (0, 10.945),
    ]
    early_pressing(upper, "jan-shoulder", shoulder, 30, 0.084)
    early_pressing(upper, "jan-cone", cone, 12, 0.097, stitches=True)
    early_pressing(upper, "jan-cap", crown, 12, 0.097)
    s = skin()
    for r, z in [shoulder[-1], cone[2], cone[4], crown[4]]:
        ring(s, "early-line", r, z, 0.016, 210)
        ring(s, "early-end", r, z + 0.009, 0.012, 210)
    drum(s, "test-weld", 0.184, 10.913, 10.956, 60, bevel=0.006)
    drum(s, "early-line", 0.065, 10.951, 10.992, 44, bevel=0.003)
    for i in range(8):
        drum(s, "titanium", 0.012, 10.947, 10.975, 6, radial(tau * i / 8, 0.143, 0))
    # The reverse of both pressings is visible when suspended.
    lid = shoulder + cone[1:] + crown[1:]
    turn(
        s,
        "early-inner",
        [(max(r - 0.011, 0), z - 0.024) for r, z in lid][::-1] + [(4.473, 7.597), (4.472, 6.114)],
        180,
    )
    turn(s, "test-weld", [(4.472, 6.114), (4.491, 6.114), (4.509, 6.126), (4.507, 6.146)], 216)
    band(s, "early-blue", 4.513, 6.135, 0.051, 240)
    for z in (6.112, 6.156, 7.477, 7.741):
        ring(s, "early-line", 4.504, z, 0.011, 210)
    for a in (0.481, 0.54, -1.007):
        plate(s, "early-dark", a, 4.515, 7.448, 0.019, 0.217, 0.033, 0.006)
    for i in range(24):
        a = 0.048 + tau * i / 24
        for z in (6.19, 7.527):
            bolt(s, "early-line", a, 4.481, z, 0.021, 0.053, n=10)
    for j in range(14):
        a = 0.019 + j * 0.017
        bolt(s, "early-brown", a, 4.483, 6.107, 0.026, 0.045, n=9)
    finish(s, "jan-weld-rings", upper)
    transfer_tabs(upper)


def first_january_underbody(lower):
    belly = node("jan-belly", lower)
    bowl = [
        (0, 1.844),
        (0.416, 1.849),
        (0.845, 1.924),
        (1.122, 1.998),
        (1.649, 2.212),
        (2.425, 2.765),
        (3.182, 3.271),
        (3.651, 3.605),
        (3.921, 3.807),
        (4.162, 4.051),
        (4.313, 4.277),
        (4.437, 4.536),
        (4.483, 4.837),
    ]
    early_pressing(belly, "jan-under-cap", bowl[:5], 12, 0.121, True)
    early_pressing(belly, "jan-under-taper", bowl[4:7], 12, 0.121, True, True)
    early_pressing(belly, "jan-under-shoulder", bowl[6:], 30, 0.084, True)
    s = skin()
    for r, z in (bowl[4], bowl[5], bowl[6], bowl[8]):
        ring(s, "early-line", r, z, 0.014, 192)
        ring(s, "test-alloy", r, z - 0.008, 0.011, 192)
    turn(
        s,
        "early-inner",
        [(4.471, 6.105), (4.469, 4.843)] + [(max(r - 0.017, 0), z + 0.023) for r, z in bowl[::-1]],
        192,
    )
    turn(s, "early-line", [(4.5, 6.105), (4.469, 6.105)], 192)
    turn(s, "test-grey", [(4.468, 4.846), (4.479, 4.274), (4.493, 4.244), (4.51, 4.244)], 192)
    drum(s, "early-end", 0.483, 1.799, 1.859, 72, bevel=0.018)
    for i in range(24):
        p = radial(i * tau / 24, 0.442, 0)
        drum(s, "test-shade", 0.017, 1.763, 1.813, 6, p)
    for x, y in ((-0.229, -0.135), (-0.157, 0.168), (0.169, 0.092), (0.04, -0.144)):
        drum(s, "early-brown", 0.054, 1.728, 1.821, 24, (x, y, 0), 0.008)
        drum(s, "test-shade", 0.083, 1.728, 1.768, 24, (x, y, 0), 0.007)
        ring(s, "test-alloy", 0.064, 1.732, 0.008, 24, 8, (x, y, 0))
    finish(s, "jan-underside", belly)


def january_first(root):
    frame = proof_frame(root, 0.365, False)
    frame.scale.z = 4.25 / 4.38
    early_chains(root)
    lower = node("jan-lower", root)
    upper = node("jan-upper", root)
    proof_wall(lower, "jan-low", [4.25, 5.459, 6.105], [-1.562, 0.403])
    proof_wall(upper, "jan-high", [6.114, 7.458, 7.755], [1.385, -0.993])
    early_skirt(lower, 4.25, 1.112, 0.064)
    early_ports(lower, 5.183, 0.064)
    s = skin()
    for i in range(60):
        a = i * tau / 60 + 0.056
        for z in (5.586, 6.002):
            bolt(s, "early-line", a, 4.486, z, 0.011, 0.033, n=8)
    for a in (0.402, 1.988, -1.066, -2.627):
        for d in (-1, 1):
            for k in range(8):
                bolt(s, "early-brown", a, 4.485, 5.519 + k * 0.072, 0.024, 0.049, d * 0.047, n=8)
    finish(s, "jan-equator", lower)
    first_january_underbody(lower)
    first_january_top(upper)
