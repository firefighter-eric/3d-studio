"""S43.1 in its open-port transfer configuration, August 2026."""


def s43_band(parent):
    # The short strip resolves to about 216 channels in the night side view.
    s = skin()
    for d in (-1, 1):
        rows = []
        for h in (3.846, 3.939, 4.523, 4.644):
            row = []
            for x, r in (
                (-0.058, 0),
                (-0.045, 0.002),
                (-0.036, 0.013),
                (-0.032, 0.041),
                (-0.021, 0.064),
                (-0.014, 0.067),
                (0.014, 0.067),
                (0.021, 0.064),
                (0.032, 0.041),
                (0.036, 0.013),
                (0.045, 0.002),
                (0.058, 0),
            ):
                end = 0.674 * r if h < 3.89 else (-0.438 * r if h > 4.58 else 0)
                row.append((x, -4.502 - r - d * 0.0025, h + end))
            rows.append(row)
        loft(s, "b18-doubler" if d > 0 else "tt14-inner", rows[::d], closed=False)
        if d < 0:
            inner = rows
        else:
            for j in (0, -1):
                loft(s, "b18-weld", [inner[j], rows[j]][:: 1 + 2 * j], closed=False)
    for d in (-1, 1):
        for j in range(9):
            bolt(s, "b18-weld", 0, 4.497, 3.912 + 0.086 * j, 0.008, 0.011, d * 0.051)
    for z in (3.863, 4.616):
        plate(s, "b18-stamp", 0, 4.503, z, 0.029, 0.083, 0.019, 0.004)
        bolt(s, "b18-hot", 0, 4.509, z, 0.011, 0.017)
    b18_repeat(s, parent, "s431-short-hats", 216, pi / 216)


def s43_barrel(parent, upper):
    s = skin()
    for i in range(3, 5) if upper else range(3):
        low = 1.829 * i
        if i == 3:
            low += 0.005
        high = 8.816 if i == 4 else round(1.829 * (i + 1), 3)
        ports = [(0, 8.273, 0.305, 0.293, False)] if i == 4 else ()
        pierced_course(s, ("tt14-cold", "tt14-finish", "tt14-bright")[i % 3], low, high, ports)
        if i not in (2, 4):
            b18_joints(s, high, i)
    if upper:
        turn(
            s,
            "tt14-inner",
            [(4.475, 5.575), (4.373, 5.537), (4.373, 5.492), (4.49, 5.492), (4.499, 5.542)],
            218,
            smooth=False,
        )
        for z in (8.714, 8.796, 8.824):
            ring(s, "b18-weld", 4.498, z, 0.015, 244)
    else:
        turn(
            s,
            "b18-side",
            [
                (4.478, 0.208),
                (4.219, 0.083),
                (4.217, 0.031),
                (4.235, 0.008),
                (4.576, 0.008),
                (4.633, 0.026),
                (4.633, 0.062),
                (4.598, 0.091),
                (4.514, 0.114),
                (4.498, 0.179),
            ],
            244,
            smooth=False,
        )
        turn(
            s,
            "b18-milled",
            [
                (4.495, 5.438),
                (4.509, 5.467),
                (4.495, 5.487),
                (4.359, 5.487),
                (4.331, 5.438),
                (4.367, 5.393),
                (4.475, 5.365),
            ],
            240,
            smooth=False,
        )
        for i in range(96):
            a = tau * i / 96
            drum(s, "test-tack", 0.032, 0, 0.019, 7, radial(a, 4.517, 0))
            drum(s, "b18-pad", 0.019, 5.481, 5.487, 16, radial(a, 4.421, 0))
        ring(s, "b18-weld", 4.516, 0.049, 0.021, 254)
        band(s, "test-grey", 4.504, 4.71, 0.037, 212)
        band(s, "b18-hot", 4.509, 3.777, 0.033, 212)
    part = finish(s, "s431-payload" if upper else "s431-base-rings", parent)
    smooth_course(part, s)
    s = skin()
    for lo, hi in ((5.618, 7.726), (8.688, 8.804)) if upper else ((1.546, 3.737), (4.739, 5.369)):
        b18_witness(s, 0, lo, hi)
    b18_repeat(s, parent, "s431-upper-lines" if upper else "s431-foot-lines", 96, pi / 96)


def s43_port(parent):
    s = skin()
    b18_reinforce(s, 0, 8.273, 0.348, 3)
    for i in (-1, 1):
        a = 0.149 * i
        for j in range(4):
            z = 8.043 + 0.166 * j
            bolt(s, "b18-side", a, 4.473, z, 0.055, 0.086, n=22)
            bolt(s, "s431-rim", a, 4.532, z, 0.036, 0.058, n=16)
            bolt(s, "b18-iris", a, 4.585, z, 0.017, 0.01, n=8)
        for j in range(5):
            z = 7.997 + 0.166 * j
            for k in range(3):
                bolt(s, "b18-weld", a, 4.498, z, 0.026, 0.027, i * (0.146 + k * 0.072), 9)
    for i in range(28):
        t = tau * i / 28
        bolt(s, "s431-rim", 0.072 * cos(t), 4.499, 8.273 + 0.321 * sin(t), 0.012, 0.019)
    finish(s, "s431-wall-port", parent)


def s43_pin_skin(u, h):
    # A flat centre on the catch shoe, then the two steep, tiled cheeks.
    root = sqrt((s43_r(10.974 + h) + 0.006) ** 2 - u * u)
    return max(root, 4.789 - 0.417 * h - 0.601 * max(0, abs(u) - 0.129))


def s43_pin(parent):
    # A cropped, blue-black patch around each red-covered catch fitting.
    unit = node("s431-pin-right", parent, at=(0, 0, 10.974), az=pi / 2)
    s = skin()
    for key, r, h, w, t in (
        ("s431-plate", 4.499, 0.178, 0.594, 0.149),
        ("b18-side", 4.577, 0.136, 0.454, 0.218),
        ("s431-cover", 4.669, 0.138, 0.387, 0.128),
    ):
        plate(s, key, 0, r, -0.055, w, h, t, 0.027)
    for dx in (-0.183, 0.183):
        plate(s, "s431-cover", 0, 4.681, -0.079, 0.084, 0.109, 0.153, 0.019, dx)
        bolt(s, "b18-milled", 0, 4.752, -0.068, 0.018, 0.013, dx)
    for dx in (-0.095, 0.095):
        plate(s, "s431-cover", 0, 4.732, -0.065, 0.025, 0.116, 0.029, 0.007, dx)
        for z in (-0.092, -0.047):
            bolt(s, "s431-root", 0, 4.745, z, 0.005, 0.007, dx)
    # The entire patch rests on a continuous faceted saddle. Follow the
    # changing width of the four rows and return the skirts into the shell.
    saddle = []
    for h, w in (
        (-0.025, 0.59),
        (0.112, 0.587),
        (0.261, 0.501),
        (0.41, 0.415),
        (0.559, 0.329),
        (0.606, 0.312),
    ):
        row = [
            radial(0, s43_pin_skin(x, h) + 0.002, h, x)
            for x in (-w, -0.83 * w, -0.58 * w, -0.129, 0.129, 0.58 * w, 0.83 * w, w)
        ]
        row.extend([radial(0, 4.32, h, w), radial(0, 4.32, h, -w)])
        saddle.append(row)
    loft(s, "s431-shade", saddle, smooth=False, caps=True)
    finish(s, "s431-shoe", unit)
    tiles = node("s431-ceramic", unit)
    # Separate raised hexagons with dark edge returns.
    for j in range(4):
        for i in range(7 - j):
            x = (i - (6 - j) / 2) * 0.172
            z = 0.082 + 0.149 * j
            s = skin()
            rows = []
            for f, b in ((0.962, 0), (1, 0.032), (0.946, 0.042)):
                row = []
                for k in range(6):
                    t = (0.5 + k) * tau / 6
                    u = x + 0.097 * f * cos(t)
                    h = z + 0.097 * f * sin(t)
                    reach = s43_pin_skin(u, h) + b
                    row.append(radial(0, reach, h, u))
                rows.append(row)
            loft(s, "s431-tile" if (i + j) % 3 else "s431-pale", rows, caps=True, smooth=False)
            finish(s, "s431-tile-" + str(j) + "-" + str(i), tiles)
    linked(unit, parent, "s431-pin-left").rotation_euler.z = -pi / 2


def s43_liner(parent):
    s = skin()
    for z, r in ((5.887, 4.467), (7.299, 4.466), (10.84, 4.439), (12.761, 4.263)):
        ring(s, "b18-side", r - 0.023, z, 0.047, 177)
    turn(
        s,
        "tt14-inner",
        [(4.262, 12.794), (3.762, 13.064), (3.405, 13.398), (2.691, 13.777), (1.72, 14.19), (0, 14.361)][
            ::-1
        ],
        184,
    )
    ring(s, "b18-iris", 3.784, 13.044, 0.033, 141)
    drum(s, "s431-plate", 0.472, 14.265, 14.373, 82, bevel=0.026)
    finish(s, "s431-liner", parent)


def header_trial(root):
    stand = node("s431-base", root)
    upper = node("s431-upper", root)
    s43_barrel(stand, False)
    s43_band(stand)
    b18_hats(stand, "s431-foot-hats", 96, 0.089, 1.39)
    s43_handling(stand)
    s43_barrel(upper, True)
    s43_slot(upper)
    s43_port(upper)
    s43_ogive(upper)
    s43_welds(upper)
    s43_attachment(upper)
    s43_pin(upper)
    s43_liner(upper)
