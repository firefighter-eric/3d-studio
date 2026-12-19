"""TT17 on transfer to Massey's. No transporter, test cage or internal plumbing."""


def b181_stock(parent, front):
    s = skin()
    for i in range(9, 11) if front else range(9):
        low = 0.727 + i * 1.829
        high = low + 1.829 if i < 10 else 20.766
        ports = []
        if i == 2:
            ports = [(0, 5.294, 0.396, 0.314, False)]
        if i == 4:
            ports = [(-pi / 5, 8.918, 0.329, 0.302, False)]
        pierced_course(
            s,
            ("b18-crown", "tt14-bright", "test-alloy", "tt14-cold")[i % 4],
            low,
            high,
            ports,
            inner="b18-shadow" if 1 <= i <= 9 else "tt14-inner",
        )
        if i < 10:
            b18_joints(s, high, i)
    if front:
        turn(
            s,
            "b18-crown",
            [
                (4.49, 20.642),
                (4.573, 20.683),
                (4.612, 20.718),
                (4.61, 20.749),
                (4.59, 20.766),
                (4.414, 20.766),
                (4.41, 20.692),
                (4.476, 20.671),
            ],
            244,
        )
        ring(s, "b18-milled", 4.595, 20.734, 0.015, 240)
    else:
        ring(s, "b18-iris", 4.492, 0.745, 0.018, 228)
        turn(
            s,
            "b18-milled",
            [
                (4.453, 0.911),
                (4.405, 0.656),
                (4.419, 0.548),
                (4.478, 0.533),
                (4.504, 0.565),
                (4.517, 0.663),
                (4.509, 0.733),
                (4.477, 0.786),
            ],
            238,
        )
        ring(s, "b18-oxide", 4.5, 0.602, 0.016, 235)
    stock = finish(s, "tt17-hi" if front else "tt17-lo", parent)
    smooth_course(stock, s)


def b181_lines(parent):
    s = skin()
    # Work around the staggered access ports. The two marks nearest the
    # openings terminate above and below the formed returns.
    for h0, h1 in ((0.777, 4.522), (5.985, 8.192), (9.643, 18.143)):
        b18_witness(s, 0, h0, h1)
    b18_repeat(s, parent, "tt17-welds", 84, pi / 84)
    s = skin()
    for j in range(14):
        a = tau * (j + 0.5) / 14
        if min(a, tau - a) > 0.284:
            b18_witness(s, a, 4.508, 5.993)
        if abs(a + pi / 5 - tau) > 0.227:
            b18_witness(s, a, 8.188, 9.652)
    finish(s, "tt17-weld-returns", parent)
    s = skin()
    b18_reinforce(s, 0, 5.294, 0.439, 5)
    b18_reinforce(s, -pi / 5, 8.918, 0.361, 4)
    for d in (-1, 1):
        a = -pi / 5 + d * 0.118
        plate(s, "b18-hot", a, 4.519, 8.918, 0.128, 1.662, 0.058, 0.019)
        plate(s, "b18-doubler", a, 4.545, 8.918, 0.103, 1.638, 0.042, 0.013)
        for h in (8.196, 8.732, 9.147, 9.652):
            bolt(s, "b18-iris", a, 4.554, h, 0.023, 0.023)
    for h in (4.686, 5.895):
        band(s, "b18-doubler", 4.504, h, 0.042, 14, (-0.166, 0.166))
    finish(s, "tt17-surround", parent)
    s = skin()
    # Paired short brackets immediately above the first band of ports.
    for a, h in ((-0.071, 3.674), (-1.326, 3.676), (0.927, 3.604)):
        plate(s, "b18-doubler", a, 4.521, h, 0.664, 0.554, 0.08, 0.024)
        for d in (-1, 1):
            plate(s, "b18-iris", a, 4.692, h, 0.051, 0.317, 0.35, 0.011, d * 0.186)
            brace(
                s,
                "b18-pad",
                radial(a, 4.586, h + 0.201, d * 0.186),
                radial(a, 4.918, h - 0.048, d * 0.186),
                0.065,
                0.085,
                a,
                0.009,
            )
        axle(s, a, 4.865, h - 0.075, 0.611, 0.067, "b18-stamp")
        rod(s, "b18-pad", radial(a, 4.828, h), radial(a + 0.079, 5.06, h + 0.077), 0.079, 24)
    for a, h in ((-0.688, 16.836), (0.286, 17.778), (-1.683, 14.691), (1.557, 10.228)):
        plate(s, "test-weld", a, 4.516, h, 0.377, 0.374, 0.059, 0.017)
        bolt(s, "b18-doubler", a, 4.535, h, 0.128, 0.088, n=36)
        bolt(s, "b18-iris", a, 4.615, h, 0.097, 0.095, n=32)
        bolt(s, "b18-safety", a, 4.7, h, 0.081, 0.043, n=20)
    finish(s, "tt17-joints", parent)


def b181_thrust(parent):
    base = node("tt17-base", parent)
    s = skin()
    turn(
        s,
        "b18-side",
        [(4.476, 2.725), (4.378, 1.98), (4.251, 1.152), (4.245, 0.708), (4.412, 0.656), (4.482, 0.683)],
        232,
    )
    ring(s, "b18-milled", 4.297, 0.697, 0.031, 208)
    turn(s, "b18-iris", [(3.795, 1.407), (3.812, 1.233), (4.313, 1.002), (4.476, 1.827), (4.48, 2.81)], 226)
    finish(s, "tt17-return", base)
    s = skin()
    # Box section shoes below the rolled edge, retaining the gaps between groups.
    plate(s, "b18-iris", 0, 4.211, 0.665, 0.941, 0.29, 0.597, 0.041)
    plate(s, "b18-milled", 0, 4.257, 0.612, 0.872, 0.079, 0.614, 0.017)
    for d in (-1, 1):
        plate(s, "b18-milled", 0, 4.269, 0.366, 0.162, 0.654, 0.433, 0.027, d * 0.297)
        plate(s, "b18-pad", 0, 4.371, 0.385, 0.138, 0.344, 0.287, 0.012, d * 0.296)
        brace(s, "b18-doubler", (d * 0.297, -4.316, 0.203), (d * 0.286, -3.865, 0.627), 0.16, 0.13, b=0.021)
        for h in (0.198, 0.361, 0.555):
            bolt(s, "titanium", 0, 4.491, h, 0.043, 0.051, d * 0.298)
    axle(s, 0, 4.197, 0.244, 0.884, 0.123, "b18-side")
    plate(s, "b18-oxide", 0, 4.187, 0.071, 0.784, 0.142, 0.502, 0.021)
    plate(s, "b18-stamp", 0, 4.198, 0.028, 0.608, 0.056, 0.299, 0.009)
    b18_repeat(s, base, "tt17-shoes", 20, pi / 20)
    head = b18_dome(base, "tt17-aft-closure", 2.855, 1.613, False, 2.16)
    s = skin()
    # Apparent plate groups modelled as capped, recessed discs. No internals.
    drum(s, "b18-side", 0.502, 0.692, 1.711, 72, (0, -3.324, 0), 0.02)
    for r, h, k in ((0.513, 0.067, "b18-milled"), (0.488, 0.081, "b18-pad"), (0.378, 0.132, "b18-iris")):
        drum(s, k, r, 1.667, 1.731 + h, 72, (0, -3.324, 0), 0.011)
    ring(s, "b18-crown", 0.48, 1.812, 0.019, 76, 8, (0, -3.324, 0))
    for j in range(14):
        a = j * tau / 14
        drum(s, "titanium", 0.019, 1.77, 1.832, 6, (0.438 * cos(a), -3.324 + 0.438 * sin(a), 0))
    brace(s, "b18-stamp", (0, -3.865, 1.76), (0, -4.229, 2.082), 0.206, 0.184, b=0.02)
    b18_repeat(s, head, "tt17-outer-plates", 20)
    s = skin()
    ring(s, "b18-iris", 2.063, 1.711, 0.044, 182)
    ring(s, "b18-hot", 1.503, 1.677, 0.026, 167)
    for n, r, k in ((10, 1.541, 0.426), (3, 0.544, 0.454)):
        for j in range(n):
            a = (j + 0.5) * tau / n
            p = radial(a, r, 0)
            drum(s, "b18-milled", k, 1.66, 1.726, 48, p, 0.013)
            drum(s, "b18-side", k * 0.834, 1.714, 1.758, 48, p, 0.011)
            ring(s, "b18-pad", k * 0.69, 1.754, 0.021, 48, 6, p)
    finish(s, "tt17-inner-plate", head)


def booster_aft_17(root):
    tank = node("tt17-body", root)
    fixture = node("test-stand", root)
    head = node("tt17-forward", tank)
    b181_stock(tank, False)
    b181_stock(head, True)
    b18_hats(head, "tt17-crown-ribs", 96, 18.175, 20.692)
    closure = b18_dome(head, "tt17-closure", 18.174, 2.244, True, 0.514)
    s = skin()
    drum(s, "b18-doubler", 0.323, 2.278, 2.365, 76, bevel=0.013)
    drum(s, "b18-iris", 0.201, 2.348, 2.457, 55, bevel=0.012)
    for k in range(12):
        drum(s, "titanium", 0.021, 2.35, 2.404, 6, radial(tau * k / 12, 0.259, 0))
    finish(s, "tt17-cover", closure)
    b181_lines(tank)
    b181_arms(tank, fixture)
    b181_taps(tank)
    b181_thrust(tank)
