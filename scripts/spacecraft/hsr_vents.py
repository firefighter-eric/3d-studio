"""Original hot-stage load head at Massey's. Two rows of openings in three pairs of sectors."""

finishes.update(
    {
        "hsr-pin": ("de8624", 0.39, 0.372),
        "hsr-grind": ("dfdcd7", 0.641, 0.394),
        "hsr-spot": ("886b53", 0.713, 0.472),
        "hsr-line": ("68554b", 0.754, 0.412),
        "hsr-web": ("bcb7b6", 0.834, 0.273),
        "hsr-polish": ("ceccca", 0.807, 0.313),
        "hsr-rim": ("dfd5c9", 0.806, 0.345),
        "hsr-grain": ("c1bfbc", 0.753, 0.341),
        "hsr-mount": ("a39c93", 0.808, 0.283),
    }
)


def vent_pitch_cell(hand):
    s = skin()
    for j in range(2):
        d = 1 if j else -1
        center = 5.487 + 0.47075 + j * 0.9415
        pitch = 4.5 * pi / 96

        def path(r, edge=False, w=0.102, h=0.421):
            pts = []
            for i in range(4):
                sx = 1 if i in (0, 3) else -1
                sy = 1 if i < 2 else -1
                corner = 0.069 if sy == d else 0.019
                for t in circle(pi * i / 2, pi * (i + 1) / 2, 10):
                    if edge:
                        x = sx * (pitch - 0.026) + 0.026 * cos(t)
                        z = sy * (0.47075 - 0.026) + 0.026 * sin(t)
                        if abs(cos(t)) > abs(sin(t)):
                            x = pitch * sx
                            z = sy * (0.47075 - 0.026) + 0.026 * sin(t) / abs(cos(t))
                        else:
                            x = sx * (pitch - 0.026) + 0.026 * cos(t) / abs(sin(t))
                            z = 0.47075 * sy
                    else:
                        x = sx * (w - corner) + corner * cos(t)
                        z = sy * (h - corner) + corner * sin(t)
                        if sy == d and hand:
                            z -= d * (0.14 - 0.108 * hand * x / w)
                    pts.append(radial(x / 4.5, r, center + z))
            return pts

        first = len(s["v"])
        loft(s, "hsr-grain", [path(4.5, True), path(4.5, w=0.116, h=0.436)])
        s.setdefault("cylinder", []).append((first, len(s["v"]), 1))
        loft(s, "hsr-rim", [path(4.5, w=0.116, h=0.436), path(4.504, w=0.108, h=0.428), path(4.497)])
        loft(s, "hsr-web", [path(4.497), path(4.468), path(4.464, w=0.107, h=0.427)])
        first = len(s["v"])
        loft(s, "tt14-inner", [path(4.464, w=0.107, h=0.427), path(4.464, True)])
        s["cylinder"].append((first, len(s["v"]), -1))
        # Discoloured weld marks shared between adjacent apertures.
        for k in range(10):
            z = center + 0.091 * (k - 4.5)
            bolt(s, "hsr-spot", 0, 4.493, z, 0.015, 0.016, pitch - 0.021, n=10)
            bolt(s, "hsr-line", 0, 4.501, z, 0.008, 0.011, pitch - 0.021, n=8)
        for k in range(4):
            x = (k - 1.5) * 0.064
            bolt(s, "hsr-spot", 0, 4.496, center - d * 0.454, 0.017, 0.014, x, n=10)
            bolt(s, "hsr-line", 0, 4.5, center - d * 0.454, 0.01, 0.012, x, n=6)
            bolt(s, "hsr-spot", 0, 4.496, center + d * 0.446, 0.011, 0.014, x, n=8)
        if hand:
            for k in range(4):
                x = hand * 0.05 * (k - 1.5)
                bolt(
                    s,
                    "hsr-spot",
                    0,
                    4.495,
                    center + d * (0.289 + 0.108 * hand * x / 0.102),
                    0.012,
                    0.013,
                    x,
                    n=8,
                )
    plate(s, "hsr-web", pi / 96, 4.37, 6.4285, 0.03, 1.846, 0.211, 0.003)
    for h in (5.514, 6.4285, 7.343):
        plate(s, "hsr-web", 0, 4.361, h, 0.295, 0.019, 0.206, 0.003)
    return s


def hsr_vents(parent):
    group = node("hsr-cells", parent)
    templates = {}
    idx = 0
    for i in range(3):
        for side in (-1, 1):
            for k in range(2, 16):
                a = i * tau / 3 + side * k * tau / 96
                hand = side if k == 2 else 0
                idx += 1
                label = "hsr-apertures-" + str(idx)
                if hand not in templates:
                    s = vent_pitch_cell(hand)
                    templates[hand] = finish(s, label, group, az=a)
                    smooth_course(templates[hand], s)
                else:
                    linked(templates[hand], group, label).rotation_euler.z = a
    s = skin()
    for j in range(2):
        a = j * tau / 6
        span = (1.5 if not j else 0.5) * tau / 96
        arc = (a - span, a + span)
        for key, r in (("hsr-grind", 4.5), ("tt14-inner", 4.46)):
            turn(s, key, [(r, 5.487), (r, 7.37)][:: 1 if r == 4.5 else -1], 14, arc=arc)
        for h in (5.512, 6.429, 7.342):
            turn(
                s,
                "hsr-mount",
                [(4.257, h - 0.01), (4.494, h - 0.01), (4.494, h + 0.01), (4.257, h + 0.01)],
                14,
                arc=arc,
                smooth=False,
            )
        for d in (-1, 1):
            plate(s, "test-rolled", a + d * span, 4.373, 6.429, 0.019, 1.858, 0.192, 0.002)
            x = d * (0.329 if not j else 0.109)
            plate(s, "test-weld", a, 4.449, 6.429, 0.042, 1.848, 0.19, 0.005, x)
            for k in range(21):
                z = 5.56 + 0.087 * k
                bolt(s, "hsr-spot", a, 4.477, z, 0.015, 0.032, x, n=8)
            if not j:
                plate(s, "hsr-web", a, 4.542, 6.425, 0.046, 1.819, 0.141, 0.009, d * 0.074)
                # Paired plug welds outside the central spine and paired rows
                # of fasteners on the wider mounting pads.
                for k in range(20):
                    h = 5.616 + 0.086 * k
                    bolt(s, "hsr-spot", a, 4.491, h, 0.017, 0.018, d * 0.232, n=10)
                    bolt(s, "hsr-line", a, 4.503, h, 0.009, 0.011, d * 0.232, n=8)
                    bolt(s, "hsr-mount", a, 4.49, h, 0.014, 0.021, d * 0.127, n=8)
                for h in (5.717, 7.141):
                    plate(s, "hsr-web", a, 4.513, h, 0.178, 0.222, 0.042, 0.008, d * 0.205)
                    for t in (-1, 1):
                        for k in (-1, 1):
                            x = d * 0.205 + t * 0.055
                            bolt(s, "hsr-spot", a, 4.533, h + 0.075 * k, 0.023, 0.016, x, n=16)
                            bolt(s, "hsr-grind", a, 4.542, h + 0.075 * k, 0.016, 0.025, x)
                for z in (5.899, 6.958):
                    brace(
                        s,
                        "bell-alloy",
                        radial(a, 4.357, z, d * 0.286),
                        radial(a, 4.357, z + (0.373 if z > 6 else -0.373), d * 0.671),
                        0.04,
                        0.148,
                        b=0.004,
                    )
        # Retaining pins and orange hardware visible on the assembled ring.
        for z in (5.633, 6.966):
            plate(s, "hsr-line", a, 4.586, z, 0.093, 0.131, 0.056, 0.009, -0.034)
            plate(s, "hsr-pin", a, 4.624, z, 0.063, 0.138, 0.056, 0.009, -0.034)
            for h in (z - 0.046, z + 0.046):
                bolt(s, "hsr-pin", a, 4.633, h, 0.042, 0.038, -0.034, n=28)
                bolt(s, "hsr-spot", a, 4.663, h, 0.018, 0.018, -0.034)
        for z in (5.542, 7.318):
            plate(s, "hsr-mount", a, 4.477, z, 0.177, 0.085, 0.236, 0.01)
            axle(s, a, 4.585, z, 0.16, 0.033)
    frame = finish(s, "hsr-brace-1", parent)
    for j in (1, 2):
        linked(frame, parent, "hsr-brace-" + str(j + 1)).rotation_euler.z = tau * j / 3
    s = skin()
    for h in (5.511, 7.348):
        turn(
            s,
            "hsr-web",
            [
                (4.252, h - 0.012),
                (4.524, h - 0.012),
                (4.525, h + 0.011),
                (4.252, h + 0.011),
                (4.252, h - 0.012),
            ],
            288,
            smooth=False,
        )
        ring(s, "hsr-spot", 4.504, h + 0.012, 0.007, 256)
    finish(s, "hsr-interfaces", parent)
