"""B18.3 before installation of the overhead compression fixture, September 2025."""

B183_JOIN = 9.291


def b183_shell(parent, forward):
    s = skin()
    start = B183_JOIN + 0.004 if forward else 0.146
    last = 18.436 if forward else B183_JOIN
    for i in range(5, 10) if forward else range(5):
        if i == 8:
            continue
        lo = round(0.146 + i * 1.829, 3)
        hi = round(lo + (3.658 if i == 7 else 1.829), 3)
        lo = max(lo, start)
        ports = [(0, 14.778, 0.529, 0.529, False)] if i == 7 else []
        key = ("b18-crown", "tt14-bright", "test-alloy", "tt14-cold")[i % 4]
        pierced_course(s, key, lo, hi, ports)
        if i == 7:
            # Divide the second and third course from the top everywhere except
            # the opening. The return on the socket itself bridges the joint.
            ring(s, "test-weld", 4.495, 14.778, 0.017, 240, 8, arc=(0.142, tau - 0.142))
            ring(s, "tt14-bright", 4.498, 14.796, 0.012, 240, 7, arc=(0.142, tau - 0.142))
            band(s, "b18-weld", 4.503, 13.858, 1.811, 2, (-0.71, -0.706))
        if hi < last - 0.002:
            b18_joints(s, hi, i)
    if forward:
        turn(
            s,
            "b18-doubler",
            [(4.368, start + 0.083), (4.369, start), (4.494, start), (4.498, start + 0.029)],
            248,
        )
        band(s, "b18-weld", 4.503, 17.504, 0.014, 240)
        for j in range(144):
            a = tau * j / 144
            band(s, "b18-iris", 4.504, 17.49, 0.02, 4, (a - 0.012, a + 0.013))
    else:
        turn(
            s,
            "b18-milled",
            [
                (4.5, last - 0.058),
                (4.496, last - 0.012),
                (4.484, last),
                (4.38, last),
                (4.355, last - 0.031),
                (4.355, last - 0.093),
                (4.475, last - 0.119),
            ],
            232,
        )
        ring(s, "b18-stamp", 4.486, last - 0.026, 0.025, 240)
        turn(
            s,
            "b18-side",
            [
                (4.476, 0.242),
                (4.361, 0.122),
                (4.258, 0.108),
                (4.255, 0.081),
                (4.317, 0.037),
                (4.432, 0.036),
                (4.495, 0.06),
                (4.508, 0.127),
                (4.5, 0.199),
            ],
            252,
        )
        ring(s, "b18-hot", 4.505, 0.091, 0.018, 240)
        for i in range(96):
            a = tau * (i + 0.5) / 96
            drum(s, "b18-stamp", 0.045, 0.021, 0.044, 18, radial(a, 4.393, 0))
            drum(s, "titanium", 0.03, 0, 0.032, 6, radial(a, 4.393, 0))
    plate_stock = finish(s, "b183-head-stock" if forward else "b183-skirt-stock", parent)
    smooth_course(plate_stock, s)


def b183_welds(parent, top):
    s = skin()
    if top:
        b18_witness(s, 0, 9.382, 13.819)
        b18_witness(s, 0, 15.767, 18.366)
    else:
        b18_witness(s, 0, 0.211, 6.799)
        b18_witness(s, 0, 8.188, 9.235)
    b18_repeat(s, parent, "b183-head-welds" if top else "b183-skirt-welds", 96, pi / 96)
    if top:
        s = skin()
        b18_witness(s, 0, 13.797, 15.781)
        lines = node("b183-lateral-welds", parent)
        ref = finish(s, "b183-lateral-1", lines, az=5.5 * tau / 96)
        for i in range(6, 91):
            linked(ref, lines, "b183-lateral-" + str(i + 1)).rotation_euler.z = tau * (i + 0.5) / 96


def b183_lower(parent):
    b183_shell(parent, False)
    b183_welds(parent, False)
    # The upper five courses have a clear bottom edge in the yard photo.
    # Place the estimated common head within the lower stiffener belt.
    skirt_internal(parent, 7.185, 96, 0.142)
    b183_bulkhead(parent)
    b18_hats(parent, "b183-belt", 96, 6.873, 8.051)
    s = skin()
    for h in (1.635, 2.926, 3.394, 5.621, 6.79):
        band(s, "b18-weld", 4.507, h, 0.018, 240)
    for a in (-1.612, -1.493, 0.626, 2.744):
        bolt(s, "b18-milled", a, 4.484, 6.462, 0.163, 0.046, n=32)
        bolt(s, "b18-side", a, 4.525, 6.462, 0.118, 0.036, n=32)
        bolt(s, "test-weld", a, 4.554, 6.462, 0.092, 0.039, n=20)
        for j in range(8):
            t = tau * j / 8
            bolt(s, "b18-iris", a, 4.53, 6.462 + 0.137 * sin(t), 0.016, 0.02, 0.137 * cos(t))
    for a, h in ((-1.387, 4.596), (-1.175, 3.414), (1.395, 4.606), (0.371, 8.64)):
        plate(s, "b18-doubler", a, 4.528, h, 0.416, 0.331, 0.11, 0.018)
        for d in (-1, 1):
            plate(s, "b18-side", a, 4.628, h, 0.051, 0.143, 0.206, 0.012, d * 0.129)
        axle(s, a, 4.674, h, 0.365, 0.049, "b18-stamp")
    for i in range(48):
        a = tau * i / 48
        plate(s, "b18-iris", a, 4.498, 0.179, 0.081, 0.151, 0.052, 0.014)
        for h in (0.147, 0.215):
            bolt(s, "b18-milled", a, 4.511, h, 0.017, 0.034)
    finish(s, "b183-belt-fittings", parent)


def truss_trial(root):
    base = node("b183-bottom", root)
    head = node("b183-upper", root)
    b183_lower(base)
    b183_shell(head, True)
    b183_welds(head, True)
    b183_front(head)
    b183_rail(head)
    b183_outer(head)
    b183_cavity(head)


def b183_bulkhead(base):
    common = b18_dome(base, "b183-common", 7.49, 2.012, False, 0.611, inner="tt14-inner")
    common.scale.x = 0.964
    common.scale.y = 0.964
    s = skin()
    turn(
        s,
        "b18-milled",
        [(4.304, 7.464), (4.38, 7.434), (4.476, 7.449), (4.484, 7.571), (4.276, 7.567), (4.304, 7.464)],
        240,
    )
    ring(s, "b18-weld", 4.338, 7.46, 0.018, 232)
    ring(s, "b18-hot", 4.302, 7.57, 0.018, 232)
    ring(s, "b18-iris", 4.454, 9.149, 0.026, 232)
    finish(s, "b183-fillet", base)
    s = skin()
    # Short channel returns stop below the rolled lip at the inspection joint.
    plate(s, "tt14-finish", 0, 4.439, 8.361, 0.058, 1.582, 0.089, 0.009)
    plate(s, "b18-milled", 0, 4.394, 8.361, 0.127, 1.574, 0.026, 0.009)
    for h in (7.622, 9.086):
        bolt(s, "b18-side", 0, 4.35, h, 0.024, 0.043, n=8)
    b18_repeat(s, base, "b183-return", 96, pi / 96)
