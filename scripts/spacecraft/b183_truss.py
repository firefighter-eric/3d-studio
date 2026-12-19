"""B18.3 exterior. The flared foot, slim upper tenons and conical
transitions are visible against the tank head in the factory picture."""


def b183_rail(head):
    rail = node("b183-truss", head)
    s = skin()
    turn(
        s,
        "b18-crown",
        [
            (4.303, 21.107),
            (4.483, 21.107),
            (4.509, 21.118),
            (4.516, 21.138),
            (4.516, 21.397),
            (4.509, 21.414),
            (4.486, 21.426),
            (4.315, 21.426),
            (4.298, 21.409),
            (4.293, 21.158),
            (4.303, 21.107),
        ],
        272,
    )
    for r, z in ((4.505, 21.134), (4.502, 21.406), (4.301, 21.139)):
        ring(s, "b18-doubler", r, z, 0.013, 248, 8)
    ring(s, "b18-iris", 4.387, 21.421, 0.009, 240)
    finish(s, "b183-band", rail)
    s = skin()
    # The dark inner web is broken into small triangles under the rim.
    for j in range(-2, 2):
        p = j * 0.075
        brace(
            s, "b18-side", radial(p, 4.267, 21.391), radial(p + 0.0375, 4.264, 21.128), 0.033, 0.059, p, 0.004
        )
        brace(
            s,
            "b18-side",
            radial(p + 0.0375, 4.264, 21.128),
            radial(p + 0.075, 4.267, 21.391),
            0.033,
            0.059,
            p,
            0.004,
        )
        for a, z in ((p, 21.378), (p + 0.0375, 21.141)):
            bolt(s, "titanium", a, 4.222, z, 0.028, 0.097, n=12)
    for z in (21.144, 21.386):
        band(s, "b18-milled", 4.255, z, 0.052, 22, (-0.159, 0.159))
    plate(s, "b18-iris", 0, 4.307, 21.234, 0.121, 0.225, 0.213, 0.007)
    for side in (-1, 1):
        a = side * 0.0181
        plate(s, "b18-doubler", a, 4.375, 21.251, 0.062, 0.328, 0.238, 0.008)
        for j in range(4):
            bolt(s, "b18-iris", a, 4.512, 21.171 + 0.055 * j, 0.011, 0.012)
    b18_repeat(s, rail, "b183-web", 20, pi / 20)
    s = skin()
    # Repeat the small pickup visible above the front strut in the bare top view.
    plate(s, "b18-milled", 0, 4.413, 21.415, 0.284, 0.021, 0.188, 0.008)
    profile = []
    for r, w in (
        (4.491, 0.112),
        (4.506, 0.099),
        (4.508, 0.052),
        (4.332, 0.052),
        (4.334, 0.098),
        (4.349, 0.112),
    ):
        profile.append([(w * cos(t), -r, 21.442 + w * sin(t)) for t in circle(0, tau, 44)[:-1]])
    loft(s, "b18-doubler", profile + [profile[0]])
    plate(s, "b18-milled", 0, 4.459, 21.288, 0.131, 0.237, 0.156, 0.013)
    for z in (21.201, 21.313):
        bolt(s, "b18-stamp", 0, 4.527, z, 0.034, 0.033, n=10)
    b18_repeat(s, rail, "b183-lugs", 5)
    s = skin()
    for side in (-1, 1):
        plate(s, "b18-side", 0, 4.522, 18.278, 0.072, 0.356, 0.112, 0.012, 0.097 * side)
        # Two mounting prongs straddle each load pad down the outside.
        rows = []
        for z, w, r in (
            (17.424, 0.014, 4.539),
            (17.485, 0.024, 4.563),
            (17.577, 0.03, 4.579),
            (18.179, 0.034, 4.603),
            (18.331, 0.041, 4.632),
        ):
            x = side * 0.119
            rows.append([(x - w, -r, z), (x + w, -r, z), (x + w, -4.495, z), (x - w, -4.495, z)])
        loft(s, "b18-oxide", rows, smooth=False, caps=True)
        for z in (17.514, 17.791, 18.051, 18.226):
            bolt(s, "b18-iris", 0, 4.542 if z < 17.63 else 4.579, z, 0.018, 0.027, 0.119 * side, 8)
        p = Vector(radial(0, 4.527, 18.346, side * 0.079))
        q = Vector(radial(side * 0.142, 4.392, 21.203))
        v = q - p

        def segment(key, profile):
            tube(s, key, [p + v * u for u, r in profile], [r for u, r in profile], 32)

        # Bright stainless sleeves, dark feet and reduced shank at the apex.
        segment("b18-iris", [(0, 0.056), (0.011, 0.066), (0.164, 0.075), (0.193, 0.088), (0.239, 0.089)])
        segment(
            "b18-crown",
            [
                (0.196, 0.083),
                (0.21, 0.101),
                (0.221, 0.109),
                (0.231, 0.11),
                (0.872, 0.11),
                (0.881, 0.107),
                (0.908, 0.093),
                (0.936, 0.066),
                (0.952, 0.06),
            ],
        )
        segment("b18-milled", [(0.946, 0.058), (0.988, 0.052), (1, 0.051)])
        for u, r in ((0.149, 0.077), (0.224, 0.107), (0.279, 0.11), (0.828, 0.11), (0.885, 0.105)):
            segment("b18-hot", [(u - 0.002, r), (u, r + 0.005), (u + 0.004, r + 0.004), (u + 0.006, r)])
        plate(s, "b18-side", side * 0.142, 4.384, 21.133, 0.093, 0.164, 0.134, 0.01)
        bolt(s, "b18-milled", side * 0.142, 4.42, 21.141, 0.037, 0.067, n=10)
    plate(s, "b18-pad", 0, 4.533, 18.292, 0.296, 0.261, 0.153, 0.021)
    plate(s, "b18-iris", 0, 4.608, 18.288, 0.201, 0.162, 0.023, 0.007)
    axle(s, 0, 4.536, 18.344, 0.285, 0.034, "titanium")
    b18_repeat(s, rail, "b183-pairs", 20)


def b183_front(head):
    s = skin()

    # Smooth spun closure. The shoulder is visible between all 40 tubes.
    def p(t, w=0):
        return ((4.492 + w) * cos(t), 18.418 + (2.279 + w) * sin(t))

    turn(s, "b18-milled", [p(t) for t in circle(0, pi / 2, 38)], 224)
    turn(s, "tt14-inner", [p(t, -0.047) for t in circle(pi / 2, 0, 30)], 176)
    for t in (0.082, 0.326, 0.609, 0.889, 1.177):
        r, h = p(t, 0.001)
        ring(s, "test-weld", r, h, 0.014, 192, 7)
    ring(s, "b18-iris", 4.495, 18.433, 0.022, 240)
    drum(s, "b18-doubler", 0.496, 20.658, 20.694, 82, bevel=0.01)
    drum(s, "b18-iris", 0.33, 20.686, 20.733, 72, bevel=0.01)
    for i in range(20):
        drum(s, "titanium", 0.019, 20.691, 20.727, 6, radial(i * tau / 20, 0.411, 0))
    finish(s, "b183-dome", head)
    s = skin()
    for a in (-0.067, 0.067):
        tube(s, "test-weld", [radial(a, *p(t, 0.003)) for t in circle(0.025, 0.609, 22)], 0.011, 8)
    tube(s, "b18-weld", [radial(0, *p(t, 0.004)) for t in circle(0.609, 1.464, 21)], 0.01, 8)
    b18_repeat(s, head, "b183-dome-welds", 20)
