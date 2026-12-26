"""Group 31-3. Flight 16 carried 24 V3 spacecraft. Use the three-aperture
layout and four-strip blankets of the deployed V3 exhibit. Approximate
the packed hardware to fit the *model's* S43 slot, rollers and guide shoes.
The two vehicles nearest the rollers share a translating parent.
"""

finishes.update(
    {
        "cargo-strut": ("b6bec2", 0.74, 0.226),
        "cargo-blanket": ("283858", 0.467, 0.302),
        "cargo-cell": ("192846", 0.491, 0.231),
        "cargo-silicon": ("394c71", 0.583, 0.181),
        "cargo-braid": ("aa7940", 0.624, 0.346),
        "cargo-sash": ("c5b9a2", 0.247, 0.527),
        "cargo-tape": ("926742", 0.472, 0.288),
        "cargo-trace": ("5f7082", 0.603, 0.292),
        "cargo-lens": ("364480", 0.573, 0.053),
        "cargo-shield": ("d4d7d8", 0.564, 0.312),
        "cargo-riser": ("4a5157", 0.72, 0.379),
        "cargo-ring": ("8a8b8c", 0.635, 0.321),
        "cargo-reflector": ("c6cacd", 0.754, 0.227),
        "cargo-stopper": ("1b2026", 0.2, 0.461),
    }
)

PACK_PITCH = 0.434
PACK_LANE = 1.386


def folded_bus(parent):
    # Tip shoes sit on S43's existing twin roller lines. The 64 mm step
    # clears the cheek plates even as the fore and aft units leave the stack.
    s = skin()
    clipped_pad(s, "carbon", 0, 0, 0.158, 5.006, 2.594, 0.044, 0.042)
    clipped_pad(s, "cargo-riser", 0, 0, 0.201, 4.982, 2.587, 0.016, 0.033)
    for d in (-1, 1):
        x = d * 2.512
        clipped_pad(s, "cargo-riser", x, 0, 0.019, 0.236, 2.559, 0.097, 0.02)
        clipped_pad(s, "cargo-stopper", x, 0, 0, 0.228, 2.531, 0.022, 0.025)
        for j in range(10):
            t = (j - 4.5) * 0.246
            box(s, "titanium", (x, t, 0.018), (0.245, 0.217, 0.017), bevel=0.003)
            for a in (-1, 1):
                rod(s, "steel", (x + 0.112 * a, t, 0.069), (x + 0.121 * a, t, 0.069), 0.015, 12)
        clipped_pad(s, "carbon-satin", x, 0, 0.109, 0.287, 2.566, 0.103, 0.019)
        # Hard points line up through all twelve tiers. Four keyed lips
        # project beyond the longitudinal runners into the guide notches.
        for a in (-1, 1):
            y = a * 1.169
            clipped_pad(s, "cargo-riser", x, y, 0.193, 0.194, 0.17, 0.196, 0.024)
            clipped_pad(s, "brushed-aluminium", x, y, 0.384, 0.201, 0.162, 0.023, 0.017)
            drum(s, "titanium", 0.062, 0.406, 0.424, 32, (x, y, 0), 0.003)
            drum(s, "seal", 0.051, 0.423, PACK_PITCH, 32, (x, y, 0), 0.002)
            for f in (-1, 1):
                for t in (-1, 1):
                    drum(s, "engine-alloy", 0.009, 0.406, 0.413, 6, (x + f * 0.077, y + t * 0.059, 0))
            box(s, "cargo-strut", (x, 1.284 * a, 0.291), (0.137, 0.146, 0.062), bevel=0.009)
            rod(s, "carbon", (x, 1.332 * a, 0.291), (x, 1.359 * a, 0.291), 0.023, 28)
            rod(s, "titanium", (x, 1.356 * a, 0.291), (x, 1.362 * a, 0.291), 0.013, 8)
    finish(s, "sl31-runners", parent, indexPads=4, runnerGauge=5.024)
    # Central beam and transverse straps between the three flat apertures.
    s = skin()
    for k in (-1, 0, 1):
        cx = 1.639 * k
        clipped_pad(s, "engine-alloy", cx, 0, 0.211, 1.577, 2.573, 0.022, 0.018)
        for d in (-1, 1):
            y = d * 0.66
            clipped_pad(s, "cargo-shield", cx, y, 0.231, 1.561, 1.241, 0.017, 0.015)
            clipped_pad(
                s, "polished-face" if k != 0 else "aluminium-face", cx, y, 0.246, 1.55, 1.232, 0.005, 0.013
            )
            # Ground braid on the edge of each half panel, and pattern
            # breaks over the two long stiffeners.
            for j in range(7):
                a = cx + (j - 3) * 0.242
                drum(s, "cargo-ring", 0.009, 0.248, 0.253, 12, (a, d * 0.066, 0))
                drum(s, "v3-carbon", 0.0048, 0.252, 0.255, 6, (a, d * 0.066, 0))
            for t in (-1, 1):
                box(s, "cargo-ring", (cx + t * 0.698, d * 1.23, 0.254), (0.092, 0.077, 0.013), bevel=0.004)
                drum(s, "carbon-satin", 0.014, 0.258, 0.266, 20, (cx + t * 0.698, d * 1.23, 0))
                drum(s, "v3-billet", 0.007, 0.265, 0.269, 6, (cx + t * 0.698, d * 1.23, 0))
    for d in (-1, 1):
        box(s, "carbon-satin", (d * 0.819, 0, 0.23), (0.039, 2.49, 0.058), bevel=0.005)
        box(s, "v3-rail", (d * 0.819, 0, 0.262), (0.021, 2.47, 0.011), bevel=0.003)
        for j in range(16):
            x = (j - 7.5) * 0.303
            rod(s, "cargo-riser", (x, 1.293 * d, 0.185), (x, 1.321 * d, 0.185), 0.017, 16)
            rod(s, "brushed-aluminium", (x, 1.319 * d, 0.185), (x, 1.325 * d, 0.185), 0.009, 6)
    finish(s, "sl31-faces", parent, apertures=3)
    s = skin()
    for d in (-1, 1):
        for z in (0.266, 0.324):
            box(s, "cargo-strut", (0, 0.041 * d, z), (5.202, 0.021, 0.017), bevel=0.002)
        for i in range(50):
            x = -2.5 + i * 0.1
            a = 0.292 + 0.029 * (-1) ** i
            rod(s, "cargo-ring", (x, 0.041 * d, a), (x + 0.1, 0.041 * d, 0.591 - a), 0.007, 6)
            if not i % 5:
                rod(s, "v3-carbon", (x, 0.041 * d, 0.239), (x, 0.041 * d, 0.322), 0.01, 8)
    box(s, "v3-rail", (0, 0, 0.33), (5.112, 0.083, 0.007), bevel=0.002)
    for i in range(21):
        box(s, "seal", ((i - 10) * 0.25, 0, 0.335), (0.076, 0.092, 0.005))
    for d in (-1, 1):
        for t in (-1, 1):
            x = d * 0.819
            rod(s, "cargo-strut", (x, 0.041 * t, 0.318), (x, 0.942 * t, 0.257), 0.011, 10)
            rod(s, "v3-rail", (x, 0.546 * t, 0.287), (x, 0.546 * t, 0.263), 0.009, 10)
            box(s, "v3-carbon", (x, 0.923 * t, 0.266), (0.049, 0.117, 0.023), bevel=0.004)
    # Shallow diagonal webs at the long edges of the side apertures.
    for x in (-1.639, 1.639):
        for t in (-1, 1):
            for off in (0.963, 1.227):
                box(s, "cargo-ring", (x, off * t, 0.254), (1.364, 0.013, 0.008))
            for i in range(12):
                px = x + (i - 6) * 0.113
                y = 1.227 if i % 2 else 0.963
                rod(s, "v3-billet", (px, y * t, 0.255), (px + 0.113, (2.19 - y) * t, 0.255), 0.006, 8)
    finish(s, "sl31-spine", parent)


def folded_blankets(parent):
    # Four 625 mm ribbons in each of two 19 m wings. Show a dark, exposed
    # outer fold with bus bars, and a compressed fan of 32 returns at the edge.
    s = skin()
    for d in (-1, 1):
        y = d * 0.915
        box(s, "v3-carbon", (0, y, 0.149), (2.533, 0.614, 0.021), bevel=0.008)
        for j in range(4):
            cx = (j - 1.5) * 0.625
            for i in range(32):
                z = 0.074 + i * 0.002039
                box(
                    s,
                    "cargo-trace" if i % 2 else "cargo-cell",
                    (cx, y + d * 0.0014 * (i % 2), z),
                    (0.619, 0.59375, 0.00161),
                )
            box(s, "cargo-blanket", (cx, y, 0.071), (0.62, 0.596, 0.005), bevel=0.0011)
            for u in range(4):
                for v in range(4):
                    x = cx + (u - 1.5) * 0.152
                    off = y + (v - 1.5) * 0.145
                    clipped_pad(
                        s,
                        "cargo-silicon" if (v + u + j) % 3 == 0 else "cargo-cell",
                        x,
                        off,
                        0.067,
                        0.149,
                        0.142,
                        0.002,
                        0.011,
                    )
                    for k in (-1, 0, 1):
                        box(s, "cargo-trace", (x + k * 0.039, off, 0.0666), (0.0018, 0.14, 0.0009))
            for t in (-1, 1):
                box(s, "engine-alloy", (cx + t * 0.31, y, 0.11), (0.006, 0.609, 0.087))
            box(s, "cargo-sash", (cx + 0.155, y, 0.066), (0.026, 0.617, 0.004))
            box(s, "cargo-sash", (cx + 0.155, d * 1.222, 0.112), (0.026, 0.006, 0.087))
        for side in (-1, 1):
            box(s, "cargo-riser", (1.274 * side, y, 0.116), (0.039, 0.649, 0.089), bevel=0.006)
            x = side * 1.314
            rod(s, "cargo-strut", (x, d * 0.604, 0.12), (x, d * 1.223, 0.12), 0.026, 24)
            for i in range(5):
                off = d * (0.657 + i * 0.132)
                rod(s, "cargo-stopper", (x, off - 0.016, 0.12), (x, off + 0.016, 0.12), 0.031, 18)
    finish(s, "sl31-folds", parent, blanketStrips=8, foldsPerStrip=32)
    s = skin()
    for d in (-1, 1):
        for x in (-1.89, 1.89):
            for j in range(3):
                y = d * (j * 0.411 + 0.211)
                clipped_pad(s, "cargo-riser", x, y, 0.075, 0.986, 0.399, 0.09, 0.024)
                clipped_pad(s, "v3-carbon", x, y, 0.069, 0.934, 0.355, 0.008, 0.011)
                for i in range(6):
                    box(s, "cargo-trace", (x + (i - 2.5) * 0.152, y, 0.067), (0.006, 0.331, 0.004))
        clipped_pad(s, "seal", 0.659 * d, 0, 0.089, 1.239, 1.146, 0.072, 0.083)
        for k in range(6):
            x = (0.16 + k * 0.188) * d
            box(s, "carbon-satin", (x, 0, 0.088), (0.172, 1.1, 0.018), bevel=0.008)
            for i in (-1, 1):
                drum(s, "titanium", 0.011, 0.075, 0.084, 8, (x, i * 0.527, 0))
    finish(s, "sl31-backplane", parent)


def nested_rf(parent):
    # A shortened hinge and stowed feed share the gap over the flat arrays.
    # The 878 mm aperture and bolt circle echo the deployed satellite.
    s = skin()
    for d in (-1, 1):
        for e in (-1, 1):
            x, y = d * 1.647, e * 0.643
            pt = (x, y, 0)
            lip = [(0.439 * t, 0.389 - 0.107 * t * t) for t in circle(0, 1, 14)]
            turn(s, "cargo-reflector", lip + [(r, z + 0.009) for r, z in lip[::-1]], 64, pt)
            ring(s, "cargo-riser", 0.438, 0.284, 0.009, 64, 6, pt)
            ring(s, "cargo-braid", 0.436, 0.293, 0.003, 64, 6, pt)
            for r in (0.284, 0.42):
                ring(s, "v3-rail", r, 0.401 - 0.107 * (r / 0.439) ** 2, 0.006, 48, 6, pt)
            for k in range(20):
                a = k * tau / 20
                path = [
                    (x + sin(a) * r, y - cos(a) * r, 0.401 - 0.107 * (r / 0.439) ** 2)
                    for r in circle(0.089, 0.422, 8)
                ]
                tube(s, "cargo-riser", path, 0.0057, 6)
                drum(s, "cargo-strut", 0.007, 0.302, 0.31, 8, (path[-1][0], path[-1][1], 0))
            # Low central lock with holes for the two arms of the fork.
            drum(s, "v3-carbon", 0.112, 0.391, 0.414, 44, pt, 0.005)
            drum(s, "cargo-strut", 0.076, 0.412, 0.419, 32, pt, 0.002)
            drum(s, "cargo-riser", 0.044, 0.418, 0.421, 24, pt)
            for k in range(8):
                a = k * pi / 4
                drum(s, "cargo-braid", 0.008, 0.412, 0.419, 6, (x + 0.094 * sin(a), y + 0.094 * cos(a), 0))
            roll = e * 1.205
            rod(s, "v3-carbon", (x - 0.212, roll, 0.321), (x + 0.212, roll, 0.321), 0.048, 28)
            for t in (-1, 1):
                px = x + t * 0.182
                box(s, "v3-rail", (px, roll, 0.291), (0.058, 0.097, 0.092), bevel=0.01)
                rod(s, "cargo-strut", (px + t * 0.026, roll, 0.321), (px + t * 0.044, roll, 0.321), 0.029, 20)
                rod(s, "v3-carbon", (px + t * 0.042, roll, 0.321), (px + t * 0.05, roll, 0.321), 0.014, 6)
                tube(
                    s,
                    "cargo-strut",
                    [
                        (px, roll, 0.321),
                        (px, y + e * 0.31, 0.359),
                        (x + t * 0.119, y + e * 0.114, 0.403),
                        (x + t * 0.092, y, 0.405),
                    ],
                    0.014,
                    14,
                )
                rod(s, "cargo-braid", (px, roll, 0.316), (px, y + e * 0.386, 0.306), 0.009, 8)
            clipped_pad(s, "cargo-stopper", x, y, 0.252, 0.332, 0.406, 0.044, 0.054)
            drum(s, "v3-rail", 0.069, 0.293, 0.338, 32, pt, 0.006)
            ring(s, "cargo-braid", 0.055, 0.333, 0.005, 24, 6, pt)
            pipe(
                s,
                "cargo-tape",
                [
                    (x - 0.188, y, 0.272),
                    (x - 0.332, y, 0.276),
                    (x - 0.359, roll, 0.269),
                    (x - 0.142, roll, 0.321),
                ],
                0.009,
                8,
            )
    finish(s, "sl31-nested-dishes", parent, backhaul=4)


def packed_terminals(parent):
    s = skin()
    for d in (-1, 1):
        row = (-1.092, -0.703, 0.703, 1.092) if d > 0 else (-0.861, 0.686, 1.068)
        for y in row:
            px = d * 2.788
            at = (px, y, 0)
            drum(s, "v3-carbon", 0.153, 0.096, 0.29, 36, at, 0.009)
            for h in (0.134, 0.251):
                ring(s, "v3-rail", 0.151, h, 0.007, 32, 6, at)
            drum(s, "cargo-riser", 0.116, 0.083, 0.102, 28, at, 0.005)
            drum(s, "v3-carbon", 0.076, 0.081, 0.087, 24, at)
            for k in range(8):
                a = tau * k / 8
                box(
                    s,
                    "cargo-riser",
                    (px + 0.154 * sin(a), y - 0.154 * cos(a), 0.193),
                    (0.035, 0.017, 0.103),
                    a,
                )
            for t in (-1, 1):
                v = y + t * 0.109
                box(s, "cargo-riser", (px - 0.145 * d, v, 0.148), (0.218, 0.035, 0.063), bevel=0.006)
                rod(
                    s, "v3-rail", (px - 0.201 * d, v, 0.147), (px + 0.041 * d, v + t * 0.05, 0.303), 0.014, 12
                )
                for u in (-1, 1):
                    drum(s, "cargo-riser", 0.006, 0.317, 0.323, 8, (px + t * 0.129, y + u * 0.129, 0))
            clipped_pad(s, "v3-rail", px, y, 0.286, 0.391, 0.354, 0.027, 0.081)
            clipped_pad(s, "polished-face", px, y, 0.311, 0.386, 0.348, 0.008, 0.079)
        box(s, "v3-carbon", (d * 2.681, 0, 0.178), (0.088, 1.05, 0.091), bevel=0.009)
        for t in (-1, 1):
            rod(s, "cargo-strut", (d * 2.525, t * 0.498, 0.109), (d * 2.711, t * 0.284, 0.188), 0.017, 12)
            for j in range(3):
                y = t * (0.469 + j * 0.026)
                pipe(
                    s,
                    "cargo-braid" if j == 1 else "seal",
                    [
                        (d * 2.534, y, 0.126),
                        (d * 2.638, y, 0.093),
                        (d * 2.703, y, 0.102),
                        (d * 2.724, y, 0.195),
                    ],
                    0.009,
                    8,
                )
    finish(s, "sl31-end-pods", parent, covers=7)
    s = skin()
    for d in (-1, 1):
        for k in (-1, 0, 1):
            x, y, z = d * (2.904 - 0.077 * abs(k)), 0.331 * k, 0.211
            a = k * 0.331

            def tip(r, u=0, v=0):
                return (x + d * (r * cos(a) - u * sin(a)), y + r * sin(a) + u * cos(a), z + v)

            def barrel(key, r, lo, hi, n=32):
                rod(s, key, tip(lo), tip(hi), r, n)

            barrel("cargo-stopper", 0.111, -0.129, 0.065)
            barrel("cargo-riser", 0.118, -0.11, -0.057)
            barrel("cargo-strut", 0.096, 0.061, 0.213, 40)
            for h in (0.072, 0.11, 0.14, 0.17, 0.191):
                barrel("carbon", 0.104, h, h + 0.009)
            barrel("v3-carbon", 0.1, 0.207, 0.251, 48)
            barrel("cargo-strut", 0.092, 0.249, 0.255, 48)
            barrel("cargo-stopper", 0.076, 0.254, 0.256, 48)
            # Dome etched with a thin interference rim, no light baked in.
            rows = []
            for r in (0.068, 0.057, 0.044, 0.028, 0.014, 0):
                rows.append(
                    [
                        tip(0.257 - 0.00095 * (r / 0.068) ** 2, r * d * cos(b), r * sin(b))
                        for b in circle(0, tau, 40)[:-1]
                    ]
                    if r
                    else [tip(0.257)]
                )
            loft(s, "cargo-lens", rows)
            for j in range(10):
                b = tau * j / 10
                u, v = 0.084 * cos(b), 0.084 * sin(b)
                rod(s, "cargo-riser", tip(0.254, u, v), tip(0.256, u, v), 0.0045, 6)
            for t in (-1, 1):
                rod(s, "cargo-strut", tip(-0.043, t * 0.099), tip(-0.043, t * 0.144), 0.046, 24)
                rod(s, "v3-carbon", tip(-0.043, t * 0.143), tip(-0.043, t * 0.146), 0.034, 20)
                rod(s, "v3-rail", tip(-0.043, t * 0.144), tip(-0.043, t * 0.15), 0.013, 6)
                rod(s, "v3-rail", (d * 2.692, y + t * 0.106, 0.172), tip(-0.043, t * 0.128), 0.021, 16)
            rod(s, "cargo-riser", (d * 2.692, y, 0.172), tip(-0.107), 0.044, 20)
    finish(s, "sl31-termini", parent, terminals=6)


def flight16_group(root):
    root["spacecraftCount"] = 24
    root["pitch"] = PACK_PITCH
    root["modelledArrangement"] = "Two lanes, stacked in twelve pairs. Estimated."
    template = None
    for j in range(12):
        deck = node(
            f"sl31-deck-{j + 1:02d}",
            root,
            (0, 0, j * PACK_PITCH),
            tier=j + 1,
            inspectionOffset=[0, 0, -8.08] if not j else [0, 0.035, 0],
        )
        for k in range(2):
            index = j * 2 + k + 1
            label = f"sl31-bus-{index:02d}"
            if template is None:
                bus = node(label, deck)
                folded_bus(bus)
                folded_blankets(bus)
                nested_rf(bus)
                packed_terminals(bus)
                template = bus
            else:
                bus = linked(template, deck, label)
            bus["sequence"] = index
            bus["lane"] = k + 1
            bus.location = (0, PACK_LANE * (1 - 2 * k), 0)
