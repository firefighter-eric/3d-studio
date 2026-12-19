"""Stock courses and doubler patterns, from the 2024 B14.1 assembly photographs."""


def b14_sheets(parent, lo, hi, prefix):
    s = skin()
    for i in range(lo, hi):
        holes = [(a * pi / 180, 19.058, 0.563, 0.563, False) for a in (30, 150, 210, 330)] if i == 10 else []
        pierced_course(
            s,
            ("tt14-bright", "b14-wall", "tt14-finish", "test-alloy")[i % 4],
            1.829 * i,
            1.829 * (i + 1) - 0.004,
            holes,
        )
    stock = finish(s, prefix + "-sheets", parent)
    smooth_course(stock, s)
    s = skin()
    for i in range(lo, hi):
        h = 1.829 * i
        ring(s, "test-tack", 4.494, h + 1.815, 0.012, 240)
        band(s, "b14-grind", 4.504, h + 1.784, 0.018, 232)
        a = (1.67 * i + 0.533) % tau if i != 10 else 0.919
        band(s, "test-weld", 4.501, h + 0.912, 1.811, 4, (a - 0.002, a + 0.002))
        for k in range(12):
            bolt(s, "b14-plug", a, 4.498, h + 0.094 + 0.146 * k, 0.013, 0.015, 0.048)
    for h in (1.829 * lo, 1.829 * hi - 0.004):
        turn(s, "tt14-hem", [(4.493, h), (4.477, h)], 240)
    finish(s, prefix + "-joints", parent)


def b14_internal(parent, prefix, lo, hi, tracks):
    root = node(prefix + "-stringers", parent)
    s = skin()
    height = hi - lo
    for x in (-0.118, 0.118):
        for mat, r, w, d in (("test-weld", 4.466, 0.067, 0.026), ("tt14-inner", 4.419, 0.019, 0.104)):
            plate(s, mat, 0, r, lo + height / 2, w, height, d, 0.004, x)
        for j in range(int(height / 0.128)):
            z = lo + 0.07 + 0.128 * j
            # Dimpled welds are visible on the outer skin directly above each channel.
            bolt(s, "b14-plug", 0, 4.491, z, 0.014, 0.018, x, n=7)
            if j % 6 == 1:
                bolt(s, "test-tack", 0, 4.491, z, 0.013, 0.021, x * 0.64, n=7)
    plate(s, "test-grey", 0, 4.366, lo + height / 2, 0.257, height, 0.017, 0.004)
    for j in range(int(height / 0.51)):
        z = lo + 0.249 + j * 0.51
        plate(s, "titanium", 0, 4.355, z, 0.197, 0.122, 0.016, 0.008)
        for x in (-0.068, 0.068):
            bolt(s, "b14-rub", pi, -4.362, z, 0.014, 0.023, x)
    section = finish(s, prefix + "-rib-1", root)
    for j in range(1, tracks):
        linked(section, root, prefix + "-rib-" + str(j + 1)).rotation_euler.z = j * tau / tracks


def b14_stiffening(parent, high):
    root = node("b141-stiffeners" if high else "b141-belt", parent)
    n = 88 if high else 96
    templates = {}
    for i in range(n):
        # Around each pin the load is carried into longer, broader strips.
        a = (i + 0.5) * tau / n
        dist = min(abs(a - k * pi) for k in range(3))
        banded = high and dist < 0.412
        split = high and abs(dist - pi / 6) < 0.147
        pair = high and dist < 0.062
        key = (banded, split, pair)
        label = ("b141-high-" if high else "b141-waist-") + str(i + 1)
        if key in templates:
            linked(templates[key], root, label).rotation_euler.z = a
            continue
        s = skin()
        lo = (14.912 if banded else 16.209) if high else 3.391
        hi = (18.381 if split else 20.074) if high else 4.682
        top = hi
        for start, stop in [(lo, 17.692), (18.651, top)] if pair else [(lo, hi)]:
            for r, width, d, key2 in (
                (4.506, 0.138 if banded else 0.071, 0.027, "b14-strip"),
                (4.558, 0.022, 0.098, "b14-wall"),
                (4.609, 0.049, 0.019, "b14-nickel"),
            ):
                plate(s, key2, 0, r, (start + stop) * 0.5, width, stop - start, d, 0.004)
            for j in range(int((stop - start - 0.072) / 0.093)):
                for side in (-1, 1):
                    bolt(s, "test-tack", 0, 4.497, start + 0.074 + 0.093 * j, 0.011, 0.019, side * 0.05, n=6)
            for z in (start + 0.06, stop - 0.06):
                plate(s, "b14-pin", 0, 4.559, z, 0.043, 0.052, 0.109, 0.005)
                bolt(s, "b14-buckle", 0, 4.604, z, 0.013, 0.023)
        if not banded:
            brace(s, "b14-pin", (0, -4.492, lo - 0.123), (0, -4.594, lo + 0.032), 0.028, 0.061, b=0.005)
        if high:
            plate(s, "tt14-inner", 0, 4.411, (hi + 16.349) / 2, 0.021, hi - 16.349, 0.143, 0.006)
            for j in range(3):
                bolt(s, "b14-plug", 0, 4.491, 19.83 + j * 0.078, 0.016, 0.017, -0.117, n=8)
        templates[key] = finish(s, label, root, az=a)


def b14_head(parent, top):
    # Retain both sealed ends. Recess the upper head to clear the four fin openings.
    s = skin()
    d = 1 if top else -1
    base = 16.105 if top else 2.52
    rise = 1.548 if top else 1.337
    path = [(4.37 * cos(t), base + rise * d * sin(t)) for t in circle(0, pi / 2, 40)]
    for i, j, key in ((0, 10, "test-grey"), (10, 27, "b14-wall"), (27, 40, "b14-rub")):
        turn(s, key, path[i : j + 1][::d], 184)
    turn(s, "tt14-inner", [(r, z - 0.036 * d) for r, z in path[::-d]], 156)
    for i in (10, 27):
        r, z = path[i]
        ring(s, "b14-strip", r, z, 0.021, 180)
        ring(s, "b14-plug", r, z - 0.03 * d, 0.013, 144)
    for j in range(18):
        t = tau * j / 18
        tube(s, "test-weld", [radial(t, r, z) for r, z in path[:28]], 0.013, 9)
    z = base + rise * d
    r = 0.206 if top else 0.372
    drum(s, "b14-strip", r + 0.067, z - 0.066, z + 0.066, 80, bevel=0.009)
    drum(s, "test-grey", r, z - 0.084, z + 0.084, 80, bevel=0.012)
    for j in range(12):
        drum(s, "titanium", 0.016, z - 0.081, z + 0.081, 6, radial(tau * j / 12, r + 0.031, 0))
    turn(
        s,
        "b14-pin",
        [
            (4.286, base - 0.048),
            (4.49, base - 0.048),
            (4.49, base + 0.05),
            (4.286, base + 0.051),
            (4.286, base - 0.048),
        ],
        224,
        smooth=False,
    )
    finish(s, "b141-front-dome" if top else "b141-common-dome", parent)
