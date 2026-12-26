"""Super Heavy B23, the first V3 tower catch. Use local nozzle height as zero.

The other V3 flight article supplies the shared outer envelope, integral hot
stage, four angular chines, exposed Raptor 3 assemblies and three fin pivots.
All additional fittings are cosmetic exterior estimates from Flight 16.
"""


def b23_crown(booster):
    # Steel wear strips on the exposed pressure dome and radial thermal seams.
    crown = node("b23-heat-cap", booster)
    s = skin()
    for lo, hi, key in (
        (0.016, 0.198, "f16-blue-steel"),
        (0.206, 0.665, "f16-edge"),
        (0.667, 1.452, "f16-dressed-steel"),
    ):
        turn(s, key, [(4.495 * cos(a), 69.247 + 1.889 * sin(a)) for a in circle(lo, hi, 12)], 192)
    for a in (0.198, 0.331, 0.667, 0.884, 1.154, 1.416):
        ring(s, "f16-tack", 4.495 * cos(a), 69.247 + 1.891 * sin(a), 0.009, 128, 6)
    drum(s, "f16-blue-steel", 0.32, 71.149, 71.191, 56, bevel=0.009)
    for i in range(24):
        drum(s, "rim", 0.013, 71.181, 71.202, 7, radial(i * tau / 24, 0.273, 0))
    finish(s, "b23-dome-skin", crown)
    # Fixed guide pads wrap around the inside of the hot-staging rim.
    s = skin()
    for side in (-1, 1):
        a = side * 0.067
        plate(s, "f16-blue-steel", a, 4.318, 72.138, 0.23, 0.265, 0.148, 0.014)
        for dx in (-0.078, 0.078):
            for z in (72.075, 72.184):
                bolt(s, "rim", a, 4.228, z, 0.015, 0.029, dx)
        for t in circle(0.07, 1.34, 14):
            r = 4.495 * cos(t)
            h = 69.247 + 1.89 * sin(t)
            drum(s, "f16-tack", 0.014, h - 0.041, h + 0.013, 6, radial(side * 0.022, r, 0))
    flight16_repeat(crown, "b23-rim-pads", s, 20)

    # Retracting connectors sit below the ship datum, at the inside edge
    # of the ring. Keep the shoe, cylinder and link separate for filming.
    connectors = node("b23-separation-guides", booster)
    for i in range(6):
        a = i * tau / 6
        base = node(f"b23-guide-{i + 1}", connectors, radial(a, 4.157, 71.961), a)
        s = skin()
        for side in (-1, 1):
            x = side * 0.158
            box(s, "f16-blue-steel", (x, -0.122, 0.025), (0.064, 0.294, 0.34), bevel=0.011)
            for z in (-0.085, 0.139):
                bolt(s, "steel", 0, -0.054, z, 0.028, 0.077, x)
        drum(s, "engine-alloy", 0.133, -0.235, 0.026, 32, bevel=0.012)
        for z in (-0.198, -0.074, 0.019):
            ring(s, "rim", 0.133, z, 0.009, 36, 6)
        finish(s, "b23-guide-case-" + str(i + 1), base)
        s = skin()
        drum(s, "f16-dressed-steel", 0.089, 0.007, 0.238, 36)
        drum(s, "titanium", 0.122, 0.178, 0.258, 32, bevel=0.008)
        box(s, "f16-edge", (0, 0, 0.285), (0.292, 0.197, 0.093), bevel=0.013)
        for d in (-1, 1):
            drum(s, "steel", 0.018, 0.316, 0.334, 8, (0.104 * d, 0, 0))
        finish(
            s, "b23-guide-shoe-" + str(i + 1), base, articulation="retract", inspectionOffset=[0, -0.193, 0]
        )


def b23_catch(booster):
    # The two opposing side bearings carry the contact hardware. The
    # third bearing must remain free of this saddle.
    for side in (-1, 1):
        index = 1 if side > 0 else 2
        group = node(
            f"b23-catch-{index}",
            booster,
            radial(side * pi / 2, 4.517, 65.25),
            side * pi / 2,
            contactSide=side,
        )
        s = skin()
        for step, key in ((0.0, "f16-blue-steel"), (0.058, "steel-C"), (0.106, "f16-tack")):
            bolt(s, key, 0, 0.511 + step, -0.358, 0.218 - step * 0.35, 0.081, n=48)
        for j in range(12):
            a = j * tau / 12
            bolt(s, "rim", 0, 0.565, -0.362 + 0.193 * sin(a), 0.014, 0.08, 0.193 * cos(a), 8)
        for d in (-1, 1):
            box(s, "engine-alloy", (0.317 * d, -0.594, -0.351), (0.229, 0.282, 0.23), bevel=0.036)
            rod(s, "titanium", (0.303 * d, -0.671, -0.429), (0.647 * d, -0.179, 0.026), 0.057, 18)
            rod(s, "f16-heat", (0.201 * d, -0.666, -0.475), (0.455 * d, -0.666, -0.475), 0.055, 22)
            for z in (-0.36, -0.285):
                for x in (0.273, 0.361):
                    bolt(s, "f16-edge", 0, 0.721, z, 0.017, 0.032, d * x, 8)
        box(s, "f16-dressed-steel", (0, -0.735, -0.555), (0.774, 0.434, 0.079), bevel=0.025)
        for t in (-0.283, -0.11, 0.11, 0.283):
            box(s, "f16-heat", (t, -0.735, -0.6), (0.076, 0.382, 0.022), bevel=0.008)
        finish(s, f"b23-catch-shoe-{index}", group)
    # Backing plates, thermally discoloured rings and paired inspection tabs.
    for index, angle in enumerate((pi / 2, -pi / 2, 0), 1):
        s = skin()
        for j in range(32):
            t = j * tau / 32
            a = angle + 0.167 * sin(t)
            h = 65.25 + 0.749 * cos(t)
            bolt(s, "f16-edge", a, 4.489, h, 0.028, 0.049, n=8)
        for d in (-1, 1):
            plate(s, "f16-blue-steel", angle + 0.203 * d, 4.495, 65.23, 0.211, 1.063, 0.115, 0.021)
            for k in range(5):
                bolt(s, "f16-dressed-steel", angle + 0.203 * d, 4.546, 64.809 + k * 0.207, 0.017, 0.03)
        finish(s, f"b23-bearing-backing-{index}", booster)


def b23_grid(grid, catch):
    # Tower camera, replay 00:53:52. The ends of the shaft have cut corners,
    # so the last diamond cells finish on a diagonal rather than a square.
    s = skin()
    half = 1.827
    corner = 0.683
    outline = [
        (-half + corner, -half),
        (half - corner, -half),
        (half, -half + corner),
        (half, half - corner),
        (half - corner, half),
        (-half + corner, half),
        (-half, half - corner),
        (-half, -half + corner),
    ]

    def pt(x, y, z):
        return (x, y - 2.433 + (0 if catch else 0.193 * z), z)

    for p, q in zip(outline, outline[1:] + outline[:1]):
        rows = []
        bays = 6 if p[0] == q[0] or p[1] == q[1] else 3
        for j in range(bays * 8 + 1):
            t = j / (bays * 8)
            u, v = (a * (1 - t) + b * t for a, b in zip(p, q))
            edge = -0.351 + 0.119 * sqrt(max(0, 1 - ((j % 8) / 4 - 1) ** 2))
            rows.append(
                [
                    pt(u * k, v * k, z)
                    for k, z in (
                        (1, edge + 0.013),
                        (1, 0.131),
                        (0.996, 0.172),
                        (0.975, 0.172),
                        (0.968, 0.138),
                        (0.968, edge + 0.021),
                        (0.981, edge),
                    )
                ]
            )
        loft(s, "carbon-satin", rows[::-1], smooth=False)

    # Clip each +/- 45 degree blade to all eight edges of the inner frame.
    # Explicitly keep the castellated cells open on both faces.
    def limits(m, b):
        bound = half * 0.974
        lo, hi = -bound, bound
        for nx, ny, d in (
            (0, 1, bound),
            (0, -1, bound),
            (1, 1, 2 * bound - corner),
            (-1, -1, 2 * bound - corner),
            (1, -1, 2 * bound - corner),
            (-1, 1, 2 * bound - corner),
        ):
            den = nx + ny * m
            cap = d - ny * b
            if den > 0:
                hi = min(hi, cap / den)
            elif den < 0:
                lo = max(lo, cap / den)
            elif cap < 0:
                return 0, 0
        return lo, hi

    count = 0
    for m in (1, -1):
        for j in range(-8, 9):
            b = 0.337 * j
            l, r = limits(m, b)
            if r - l < 0.05:
                continue
            rows = []
            for z, thick in ((-0.251, 0.007), (-0.217, 0.015), (0.141, 0.015), (0.166, 0.007)):
                rows.append([pt(x, m * x + b + d * thick, z) for x, d in ((l, -1), (r, -1), (r, 1), (l, 1))])
            loft(s, "engine-alloy", rows, smooth=False, caps=True)
            count += 1
    for i in (-1, 1):
        for j in (-1, 1):
            rod(s, "titanium", pt(i * 1.09, j * 1.794, 0.122), pt(i * 1.794, j * 1.09, 0.122), 0.036, 10)
    finish(s, "b23-fin-frame", grid, cornerCuts=8, bladeCount=count)
    # Steering is visible on the return. These angles illustrate independent
    # movement around each radial shaft, not measured guidance telemetry.
    tilt = {1: 0.095, 2: -0.061, 3: 0.152}[int(grid["part"].split("-")[-1])]
    grid["inspectionTurn"] = [0, 0, tilt]


def b23_dimpling(booster):
    # Rows of small elongated marks on the cap are particularly clear in
    # the overhead catch. Lay the spots on the local ellipsoid, not a plane.
    s = skin()
    for j in range(21):
        t = 0.12 + j * 0.057
        n = 4 if j < 10 else 3 if j < 16 else 2
        for lane in range(n):
            b = (lane - (n - 1) * 0.5) * 0.031
            path = []
            for offset, width in ((-0.021, 0.016), (-0.014, 0.023), (0.014, 0.023), (0.021, 0.016)):
                a = t + offset
                r = 4.499 * cos(a)
                z = 69.252 + 1.893 * sin(a)
                path.append(
                    [
                        radial(b + v * width / r, r + q * cos(a), z + q * sin(a))
                        for v, q in ((-1, 0), (0, 0.004), (1, 0), (0, -0.02))
                    ]
                )
            loft(s, "f16-tack" if (lane + j) % 3 else "f16-heat", path, caps=True)
    flight16_repeat(booster, "b23-dome-tacks", s, 48, pi / 48)
