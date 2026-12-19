"""July 2022 structural-test hardware. The cap, bridles and floor unit detach together."""

finishes.update(
    {
        "crown-navy": ("2f3039", 0.585, 0.388),
        "crown-gunmetal": ("454451", 0.628, 0.315),
        "crown-enamel": ("d3d5d6", 0.33, 0.315),
        "sling-fold": ("23212b", 0.096, 0.713),
        "sling-weave": ("34313f", 0.151, 0.606),
        "sling-purple": ("483959", 0.159, 0.581),
        "crown-hook": ("ac563c", 0.315, 0.431),
        "crown-cast": ("714133", 0.416, 0.497),
        "crown-bronze": ("ac9060", 0.716, 0.417),
        "crown-wear": ("95776a", 0.576, 0.469),
        "crown-chart": ("4b7784", 0.117, 0.398),
    }
)


def b71_ropes(stand):
    s = skin()
    # Polished lower stem and the wide pin joining the two painted eyes.
    for r, lo, hi, key in (
        (0.098, 4.701, 4.822, "b21-fluid"),
        (0.086, 4.804, 6.219, "steel"),
        (0.159, 6.014, 6.184, "crown-bronze"),
    ):
        drum(s, key, r, lo, hi, 34, (0, -5.242, 0), 0.01)
    plate(s, "crown-wear", 0, 5.238, 6.232, 0.247, 0.348, 0.296, 0.028)

    def shaft(r, dx0, dx1, rad, z, key):
        rod(s, key, (dx0, -r, z), (dx1, -r, z), rad, 32)

    shaft(5.232, -0.314, 0.314, 0.177, 6.302, "crown-bronze")
    shaft(5.243, -0.303, 0.303, 0.17, 15.283, "crown-hook")
    # Thick protective sleeve with compressed fabric towards both swages.
    for d in (-1, 1):
        x = d * 0.218
        for z, sign in ((6.304, 1), (15.278, -1)):
            shaft(5.237, x - 0.084, x + 0.084, 0.259, z, "crown-hook")
            shaft(5.237, x + 0.08 * d, x + 0.114 * d, 0.181, z, "crown-wear")
            shaft(5.237, x + 0.11 * d, x + 0.136 * d, 0.148, z, "crown-bronze")
            shaft(5.237, x + 0.126 * d, x + 0.148 * d, 0.083, z, "steel")
            for k in range(8):
                a = k * tau / 8
                shaft(
                    5.237 + 0.115 * cos(a),
                    x + 0.123 * d,
                    x + 0.143 * d,
                    0.012,
                    z + 0.115 * sin(a),
                    "titanium",
                )
            # Forged tapered portion between the eye and the sleeve.
            loft(
                s,
                "crown-hook",
                [
                    [
                        (x + w * cos(a), -5.237 + depth * sin(a), z + delta * sign)
                        for a in circle(0, tau, 24)[:-1]
                    ]
                    for delta, w, depth in (
                        (0.044, 0.103, 0.236),
                        (0.142, 0.099, 0.216),
                        (0.298, 0.068, 0.152),
                        (0.622, 0.089, 0.111),
                        (0.849, 0.088, 0.104),
                    )
                ][::sign],
                caps=True,
            )
            for dz, r, key in (
                (0.717, 0.104, "crown-cast"),
                (0.778, 0.114, "crown-bronze"),
                (0.86, 0.119, "sling-purple"),
            ):
                ring(s, key, r, z + sign * dz, 0.027, 28, 7, (x, -5.237, 0))
        rows = []
        for j in range(235):
            u = j / 234
            z = 7.045 + 7.452 * u
            off = 0.009 * sin(34 * u + 1.56 * d) * sin(u * pi)
            thick = 0.099 + 0.007 * sin(87 * u + d) + 0.006 * sin(363 * u) + 0.003 * sin(128 * u - d)
            row = []
            for a in circle(0, tau, 12)[:-1]:
                wrinkle = 0.009 * sin(4 * a + 301 * u) + 0.004 * sin(3 * a - 87 * u + d)
                row.append(
                    (
                        x + off + cos(a) * (thick + wrinkle),
                        -5.236 - 0.049 * sin(pi * u) + sin(a) * (thick + wrinkle),
                        z + 0.019 * sin(2 * a + 43 * u),
                    )
                )
            rows.append(row)
        loft(s, "sling-fold", rows)
        for z in (7.086, 14.457):
            drum(s, "sling-weave", 0.116, z - 0.074, z + 0.062, 24, (x, -5.237, 0), 0.008)
            ring(s, "titanium", 0.115, z - 0.067, 0.008, 24, 6, (x, -5.237, 0))
        for i in range(3):
            t = i * tau / 3
            path = []
            for j in range(58):
                u = j / 57
                a = t + 0.239 * sin(19 * u + d)
                path.append(
                    (x + 0.101 * cos(a), -5.24 - 0.049 * sin(pi * u) + 0.101 * sin(a), 7.131 + u * 7.206)
                )
            tube(s, "sling-weave", path, 0.007, 6)
    # Upper clevis and radial ears under the walkway.
    plate(s, "crown-gunmetal", 0, 5.171, 15.542, 0.188, 0.544, 0.419, 0.016)
    plate(s, "crown-wear", 0, 5.16, 15.591, 0.263, 0.287, 0.461, 0.012)
    plate(s, "crown-navy", 0, 5.029, 15.517, 0.079, 0.538, 0.686, 0.011)
    b21_series(s, stand, "b71-suspension", 20)


def b71_rim(parent):
    s = skin()
    d = pi / 20
    for z in (15.697, 16.2542, 16.7776):
        if z < 16:
            ring(s, "crown-gunmetal", 5.768, z, 0.067, 16, 8, arc=(-d, d))
        else:
            # Small radiused corners leave a gap between adjacent handrail panels.
            path = [radial(-d + 0.007, 5.744, 15.7057), radial(-d + 0.007, 5.744, z - 0.071)]
            path.extend(
                radial(-d + 0.007 + 0.017 * (1 - cos(t)), 5.744, z - 0.071 + 0.071 * sin(t))
                for t in circle(0.024, pi / 2, 4)
            )
            path.extend(radial(a, 5.744, z) for a in circle(-d + 0.026, d - 0.026, 10))
            path.extend(
                radial(d - 0.007 - 0.017 * (1 - cos(t)), 5.744, z - 0.071 + 0.071 * sin(t))
                for t in circle(pi / 2, 0.024, 4)
            )
            path.extend([radial(d - 0.007, 5.744, z - 0.073), radial(d - 0.007, 5.744, 15.723)])
            if z < 16.6:
                path = path[1:-1]
            tube(s, "crown-enamel", path, 0.023, 10)
    for d in (-1, 1):
        plate(s, "crown-gunmetal", 0, 5.318, 15.5928, 0.092, 0.158, 1.026, 0.015, d * 0.771)
        brace(s, "crown-navy", (0.474 * d, -4.989, 15.7204), (0.414 * d, -4.633, 17.1023), 0.083, 0.116)
        plate(s, "crown-navy", 0, 4.855, 16.3541, 0.821, 1.662, 0.053, 0.009, d * 0.448)
        for z in (15.7959, 16.9747):
            bolt(s, "titanium", 0, 4.897, z, 0.032, 0.063, d * 0.576, 8)
    for i in range(13):
        plate(s, "crown-gunmetal", 0, 5.296, 15.723, 0.068, 0.051, 0.882, 0.004, 0.105 * (i - 6))
    b21_series(s, parent, "b71-walkway", 20, pi / 20)


def b71_hat(stand):
    cap = node("b71-cap", stand)
    s = skin()
    turn(
        s,
        "crown-navy",
        [
            (4.773, 15.1345),
            (4.797, 15.059),
            (4.855, 15.059),
            (4.887, 15.1059),
            (4.887, 15.6232),
            (4.813, 15.6761),
            (4.746, 17.1057),
            (4.081, 17.1083),
            (4.081, 16.166),
            (4.773, 16.166),
            (4.773, 15.1345),
        ],
        200,
    )
    for z in (15.0833, 15.6154, 17.0172):
        ring(s, "crown-gunmetal", 4.873 if z < 16.5 else 4.747, z, 0.04, 160)
    turn(s, "crown-gunmetal", [(4.773, 15.6501), (5.747, 15.6501), (5.754, 15.6961), (4.76, 15.6996)], 160)
    turn(
        s,
        "crown-navy",
        [
            (3.68, 17.0137),
            (5.092, 17.0137),
            (5.144, 17.0554),
            (5.144, 17.117),
            (5.079, 17.15),
            (3.68, 17.1535),
            (3.68, 17.0137),
        ],
        160,
    )
    ring(s, "titanium", 5.134, 17.0884, 0.038, 144)
    for i in range(20):
        a = tau * i / 20
        plate(s, "crown-navy", a, 4.293, 17.13, 0.202, 0.198, 1.508, 0.013)
        for r in (3.911, 4.778):
            for d in (-1, 1):
                drum(s, "titanium", 0.032, 17.2108, 17.2602, 6, radial(a, r, 0, 0.052 * d))
    for d in (-1, 1):
        x = d * 1.56 + 0.488
        brace(s, "crown-navy", (x, -4.316, 17.2238), (x, 4.316, 17.2238), 0.228, 0.252, 0)
        for j in range(6):
            y = -3.88 + 1.538 * j
            if d == 1:
                plate(s, "crown-gunmetal", 0, -y, 17.3696, 3.508, 0.183, 0.148, 0.011, 0.488)
            plate(s, "titanium", 0, -y, 17.3401, 0.28, 0.035, 0.21, 0.014, x)
    finish(s, "b71-top-band", cap)
    b71_rim(cap)
    s = skin()
    # Horizontal white vessel, ladder rungs, narrow access platform and guard rails.
    for d in (-1, 1):
        x = 0.488 + d * 1.12
        for j in range(5):
            y = -3.547 + 1.773 * j
            rod(s, "crown-gunmetal", (x, y, 17.3201), (x, y, 19.8052), 0.029, 9)
            plate(s, "crown-gunmetal", 0, -y, 17.6291, 0.094, 0.587, 0.109, 0.012, x)
        for z in (17.722, 18.5223, 19.1855, 19.7983):
            rod(s, "crown-gunmetal", (x, -3.57, z), (x, 3.57, z), 0.028, 10)
        for k in (-1, 1):
            y = 3.491 * k
            plate(s, "crown-navy", 0, -y, 17.854, 0.117, 1.156, 0.177, 0.012, x)
            if d == 1:
                rod(s, "crown-gunmetal", (0.488 - 1.109, y, 17.6352), (0.488 + 1.109, y, 17.6352), 0.043, 10)
            brace(s, "crown-gunmetal", (x, y, 17.4842), (x - d * 0.812, y, 18.0111), 0.076, 0.188)
    for m in range(31):
        plate(s, "crown-gunmetal", 0, 3.532 - 0.233 * m, 17.4642, 2.327, 0.064, 0.211, 0.005, 0.488)
    for j in range(8):
        rod(s, "steel", (-1.163, -3.492, 17.5259 + 0.283 * j), (-0.618, -3.492, 17.5259 + 0.283 * j), 0.017)
    for x in (-1.165, -0.621):
        rod(s, "crown-navy", (x, -3.493, 17.3323), (x, -3.493, 19.8026), 0.023)
    # The tube is built upright in its own mesh, then laid on the saddles.
    for sign in (-1, 1):
        y = sign * 2.497
        # Curved trough follows the end bands of the vessel.
        rows = []
        for t in circle(-1.133, 1.133, 48):
            x = 0.488 + 0.897 * sin(t)
            h = 18.652 - 0.897 * cos(t)
            rows.append(
                [(x, y - 0.126, 17.439), (x, y + 0.126, 17.439), (x, y + 0.126, h), (x, y - 0.126, h)]
            )
        loft(s, "crown-gunmetal", rows, caps=True, smooth=False)
        for d in (-1, 1):
            tube(
                s,
                "titanium",
                [
                    (0.488 + 0.913 * sin(t), y + 0.12 * d, 18.652 - 0.913 * cos(t))
                    for t in circle(-1.133, 1.133, 32)
                ],
                0.017,
                10,
            )
            plate(s, "crown-navy", 0, -y, 17.512, 0.193, 0.103, 0.351, 0.013, 0.488 + d * 0.804)
    finish(s, "b71-crown-rack", cap)
    s = skin()
    turn(
        s,
        "crown-enamel",
        [
            (0, -3.232),
            (0.328, -3.205),
            (0.58, -3.149),
            (0.743, -3.033),
            (0.836, -2.879),
            (0.874, -2.628),
            (0.874, 2.628),
            (0.836, 2.879),
            (0.743, 3.033),
            (0.58, 3.149),
            (0.328, 3.205),
            (0, 3.232),
        ],
        112,
    )
    for z in (-2.585, -2.412, 2.412, 2.585):
        ring(s, "titanium", 0.873, z, 0.019, 96)
    for z in (-1.403, 0, 1.403):
        ring(s, "test-alloy", 0.872, z, 0.007, 88)
    for i in range(2):
        a = pi * (-0.049 if i == 0 else 0.077)
        bolt(s, "steel", a, 0.816, 2.429, 0.062, 0.327, n=24)
        bolt(s, "test-tack", a, 1.061, 2.429, 0.111, 0.08, n=20)
        bolt(s, "crown-chart" if i else "crown-hook", a, 1.129, 2.429, 0.067, 0.041, n=14)
    vessel = finish(s, "b71-white-vessel", cap, (0.488, 0, 18.652))
    vessel.rotation_euler.x = -pi / 2
    b71_ropes(stand)
