"""Linked exterior vessels, saddles and access ladders for the Starbase views.

Dimensions below are camera-fit estimates. No interior or process model.
"""

finishes.update(
    {
        "yard-white": ("ecebe5", 0.236, 0.451),
        "yard-wrap": ("dddfde", 0.27, 0.42),
        "yard-seam": ("bcbfbe", 0.497, 0.426),
        "yard-shell": ("d8d6cd", 0.211, 0.511),
        "yard-band": ("999b9d", 0.366, 0.55),
        "yard-grey": ("8a8c8d", 0.31, 0.597),
        "yard-iron": ("515459", 0.33, 0.672),
        "yard-mask": ("333941", 0.265, 0.631),
        "yard-cream": ("e4ded0", 0.267, 0.536),
        "yard-black": ("323439", 0.206, 0.616),
        "yard-grit": ("a49d92", 0.022, 0.891),
        "yard-tan": ("aaa397", 0.018, 0.845),
        "yard-path": ("bdb6a9", 0.027, 0.85),
        "yard-lid": ("c2c4c2", 0.526, 0.371),
        "yard-blush": ("9b6f61", 0.217, 0.633),
        "yard-sign": ("f7ca56", 0.251, 0.401),
    }
)


def yard_capsule(s, key, r, h, cap, count=72):
    # Seamless tangent at the two knuckles. Additional lip rings catch
    # grazing light in a broadside view, without a tiled band texture.
    stations = circle(0, pi / 2, 12)
    lo = [(r * sin(a), -h + cap - cap * cos(a)) for a in stations]
    turn(s, key, lo + [(u, -v) for u, v in reversed(lo)], count)
    for z in (cap - h, h - cap):
        ring(s, "yard-seam", r - 0.012, z, 0.034, count, 7)
        band(s, "yard-wrap", r + 0.009, z, 0.193, count)


def yard_round_hatch(s, r, z):
    for key, a, b, k in (
        ("yard-band", -0.14, 0.173, 0.419),
        ("yard-seam", 0.164, 0.252, 0.509),
        ("sb-shadow", 0.251, 0.281, 0.482),
        ("yard-wrap", 0.274, 0.341, 0.516),
        ("yard-white", 0.334, 0.368, 0.415),
    ):
        bolt(s, key, 0, r + a, z, k, b - a, 0, 48)
    for j in range(20):
        a = j * pi / 10
        bolt(s, "sb-flange", 0, r + 0.339, z + 0.461 * cos(a), 0.034, 0.031, 0.461 * sin(a))
        bolt(s, "yard-lid", 0, r + 0.369, z + 0.461 * cos(a), 0.016, 0.017, 0.461 * sin(a), 8)
    for k in (-1, 1):
        pipe(
            s,
            "sb-rail",
            [
                (0.143 * k, -r - 0.346, z - 0.132),
                (0.143 * k, -r - 0.449, z - 0.132),
                (0.143 * k, -r - 0.449, z + 0.132),
                (0.143 * k, -r - 0.346, z + 0.132),
            ],
            0.017,
            8,
        )


def yard_horizontal(parent):
    group = node("yard-tanker", parent)
    r, h, axis = 3.433, 26.093, 4.924
    s = skin()
    yard_capsule(s, "yard-white", r, h, 1.774)
    for d in (-1, 1):
        for j in range(11):
            z = d * (j + 0.5) * 2.188
            band(s, "yard-wrap" if j % 4 else "yard-seam", r + 0.008, z, 0.048, 72)
        for t in (0.5236, 1.571, 2.618):
            rod(
                s,
                "yard-wrap",
                radial(d * t, r - 0.008, 1.768 - h),
                radial(d * t, r - 0.008, h - 1.768),
                0.021,
                8,
            )
        for z in (12, 22):
            bolt(s, "yard-wrap", 0, r - 0.04, d * z, 0.169, 0.374, n=18)
            bolt(s, "sb-rail", 0, r + 0.319, d * z, 0.209, 0.067, n=18)
    yard_round_hatch(s, r, -20.043)
    # The lower manway, blind flanges, support clips and vents are visible
    # from the ends of both rows. They are part of the outer jacket.
    for d in (-1, 1):
        for x, y, u in (
            (0, -0.011, 0.477),
            (-1.11, 0.816, 0.293),
            (1.133, 0.837, 0.225),
            (0.521, -1.216, 0.167),
        ):
            z = h * d
            drum(
                s,
                "yard-wrap",
                u,
                min(z - 0.522 * d, z + 0.329 * d),
                max(z - 0.522 * d, z + 0.329 * d),
                28,
                (x, y, 0),
            )
            for delta, key, k in (
                (0.259, "sb-rail", 1.27),
                (0.318, "yard-seam", 1.18),
                (0.352, "yard-white", 1),
            ):
                drum(s, key, u * k, z + d * delta - 0.032, z + d * delta + 0.032, 32, (x, y, 0))
            for j in range(10):
                a = j * pi / 5
                drum(
                    s,
                    "sb-shoe",
                    0.024,
                    z + 0.361 * d - 0.031,
                    z + 0.361 * d + 0.031,
                    6,
                    (x + u * 1.101 * cos(a), y + u * 1.101 * sin(a), 0),
                )
        for x in (-1, 1):
            pipe(
                s,
                "yard-seam",
                [
                    (x * 1.2, 1.227, d * (h - 0.793)),
                    (x * 1.2, 1.227, d * (h + 0.516)),
                    (x * 1.2, 3.726, d * (h + 0.516)),
                    (x * 1.2, 3.726, d * (h - 1.628)),
                ],
                0.078,
                9,
            )
        for j in range(4):
            y = 1.342 + j * 0.61
            box(s, "yard-band", (1.205, y, d * (h + 0.445)), (0.243, 0.08, 0.303))
    shell = finish(s, "yard-jacket", group, (0, 0, axis))
    shell.rotation_euler.x = -pi / 2
    s = skin()
    for y in (-17.108, 17.108):
        # The steel saddle is an arc following the cylinder, not a box
        # passing through its lower half.
        rows = []
        for a in circle(-1.119, 1.119, 38):
            rows.append(
                [
                    (q * sin(a), y + v, axis - q * cos(a))
                    for q, v in (
                        (r + 0.163, -0.426),
                        (r + 0.163, 0.426),
                        (r - 0.032, 0.426),
                        (r - 0.032, -0.426),
                    )
                ]
            )
        loft(s, "yard-seam", rows, caps=True)
        box(s, "sb-concrete", (0, y, 0.414), (6.431, 1.843, 0.828), bevel=0.053)
        box(s, "yard-iron", (0, y, 0.921), (6.014, 1.341, 0.211), bevel=0.025)
        for k in range(-4, 5):
            x = 0.712 * k
            z = axis - sqrt((r + 0.087) ** 2 - x * x)
            box(s, "yard-grey", (x, y, (z + 1) / 2), (0.076, 0.85, z - 1.0), bevel=0.01)
            box(s, "yard-grey", (x, y, 0.993), (0.372, 1.152, 0.047))
        for d in (-1, 1):
            sb_bolts(
                s, (-2.83, y + d * 0.56, 1.024), (2.83, y + d * 0.56, 1.024), 10, 0.047, 0.063, "sb-shoe"
            )
            for k in (-1, 1):
                sb_line(
                    s,
                    "yard-band",
                    (d * 2.708, y + k * 0.414, 1.01),
                    (d * 3.087, y + k * 0.414, 3.21),
                    0.117,
                    0.137,
                )
    # Short platform above the near knuckle and cage over the end ladder.
    sb_walk(s, 0, -23.31, 8.536, 1.561, 2.373, "rl")
    sb_ladder(s, 0, -26.893, 0.129, 8.541, 0.618)
    sb_walk(s, 0, -25.661, 8.536, 1.159, 2.357, "rl", False)
    for d in (-1, 1):
        sb_line(s, "yard-seam", (d * 0.544, -26.518, 8.382), (d * 0.544, -24.639, 7.818), 0.072, 0.093)
        box(s, "yard-sign", (d * 0.414, -26.949, 1.963), (0.125, 0.075, 0.288))
    finish(s, "yard-saddles", group)
    return group


def yard_upright(parent):
    s = skin()
    drum(s, "sb-concrete", 3.357, 0, 1.214, 44, bevel=0.083)
    drum(s, "yard-band", 2.819, 1.19, 1.511, 46, bevel=0.039)
    drum(s, "yard-shell", 2.642, 1.46, 3.821, 56)
    for j in range(12):
        a = j * pi / 6
        plate(s, "yard-white", a, 2.662, 2.283, 0.172, 1.581, 0.426, 0.016)
        for d in (-1, 1):
            drum(s, "sb-flange", 0.062, 1.21, 1.41, 8, radial(a, 3.041, 0, d * 0.114))
    lower = finish(s, "yard-foot", parent)
    s = skin()
    yard_capsule(s, "yard-wrap", 2.953, 13.815, 1.823, 64)
    for j in range(10):
        band(s, "yard-white", 2.962, (j - 4.5) * 2.271, 0.073, 56)
    for d in (-1, 1):
        a = 1.367 * d
        r = 3.086
        pipe(
            s,
            "yard-band",
            [
                radial(a, r - 0.591, -11.827),
                radial(a, r, -11.283),
                radial(a, r, 11.711),
                radial(a, 2.562, 12.184),
            ],
            0.108,
            9,
        )
        for j in range(8):
            plate(s, "yard-white", a, r - 0.014, (j - 3.5) * 2.932, 0.264, 0.091, 0.374, 0.014)
    yard_round_hatch(s, 2.94, -9.65)
    finish(s, "yard-bottle", lower, (0, 0, 15.48))
    s = skin()
    sb_ladder(s, -0.039, -3.201, 1.296, 26.53, 0.601)
    for j in range(7):
        box(s, "yard-seam", (0, -3.022, 2.417 + j * 4.077), (0.763, 0.469, 0.118))
    sb_walk(s, 0, -2.342, 27.883, 1.344, 1.64, "rl", False)
    for r, z, b in (
        (1.449, 28.957, 0.094),
        (1.469, 29.063, 0.086),
        (1.459, 29.579, 0.032),
        (1.459, 30.108, 0.039),
    ):
        ring(s, "sb-rail", r, z, b, 36, 7)
    for j in range(18):
        a = j * pi / 9
        rod(s, "sb-rail", radial(a, 1.459, 28.928), radial(a, 1.459, 30.109), 0.026, 7)
    drum(s, "yard-lid", 1.398, 28.914, 29.069, 36)
    drum(s, "yard-white", 0.683, 29.03, 29.416, 26)
    drum(s, "sb-rail", 0.722, 29.391, 29.469, 26)
    sb_steps(s, (0, -2.061, 27.873), (0, -1.153, 29.053), 0.764, 6)
    for d in (-1, 1):
        pipe(
            s,
            "yard-wrap",
            [(d * 0.638, -3.265, 2.371), (d * 0.638, -3.069, 2.616), (d * 0.638, -2.631, 2.616)],
            0.126,
            9,
        )
    finish(s, "yard-top-rail", lower)
    return lower


def yard_header(parent):
    # Short, linked bay with pipe shoes and expansion bends at intervals.
    s = skin()
    x = -5
    for d in (-1, 1):
        y = d * 2.374
        box(s, "sb-concrete", (x, y, 0.415), (1.357, 1.489, 0.831), bevel=0.036)
        box(s, "sb-flange", (x, y, 0.861), (0.938, 1.018, 0.173))
        sb_line(s, "sb-flange", (x, y, 0.903), (x, y, 7.812), 0.338, 0.392, True)
        for z in (1.844, 5.214):
            sb_line(s, "sb-primer", (x, y, z), (x + 4.929, y, z + 2.288), 0.109, 0.137)
            sb_line(s, "sb-primer", (x + 4.929, y, z + 2.288), (x + 10, y, z), 0.109, 0.137)
        for z in (1.616, 4.335, 7.396):
            sb_line(s, "sb-flange", (x, y, z), (x + 10.006, y, z), 0.326, 0.373, True)
    for z in (1.611, 4.173, 7.239):
        sb_line(s, "sb-primer", (x, -2.813, z), (x, 2.813, z), 0.343, 0.304, True)
    for j in range(3):
        for k in range(4):
            y = (k - 1.5) * 1.092
            r = (0.423, 0.322, 0.253)[j]
            z = (1.873, 4.438, 7.517)[j] + r
            rod(s, ("sb-zinc", "sb-shoe", "yard-wrap", "sb-rail")[(k + j) % 4], (-5, y, z), (5, y, z), r, 14)
            for x in (-4.619, 3.351):
                rod(s, "yard-grey", (x, y, z), (x + 0.106, y, z), r * 1.115, 16)
            box(s, "sb-flange", (-5, y, z - r), (0.441, 0.825, 0.181))
            for d in (-1, 1):
                box(s, "sb-primer", (-5, y + r * d, z), (0.049, 0.048, 2 * r + 0.068))
    return finish(s, "yard-gallery", parent)
