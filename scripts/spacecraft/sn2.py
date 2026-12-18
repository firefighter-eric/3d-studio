"""SN2 in early March 2020. Separate the black transport frame from the short article."""


def sn2_lid(body):
    s = skin()
    turn(
        s,
        "test-alloy",
        [(4.494, 11.531), (4.471, 11.548), (4.394, 11.541), (4.265, 11.519), (4.222, 11.52)],
        192,
    )
    stations = [
        (4.496, 11.421),
        (4.228, 11.562),
        (3.991, 11.927),
        (3.58, 12.337),
        (3.361, 12.488),
        (1.819, 13.521),
        (1.626, 13.704),
        (1.332, 13.854),
        (1.062, 13.951),
        (0.751, 14.041),
        (0.385, 14.102),
        (0.0, 14.134),
    ]
    for i, (n, rows) in enumerate(((24, stations[:5]), (8, stations[4:7]), (12, stations[6:]))):
        for j in range(n):
            a = tau * (j + 0.5) / n + (0.119 if i == 0 else 0)
            turn(
                s,
                ["test-grey", "test-grey", "test-alloy", "test-grey", "test-grey"][j % 5],
                rows,
                192 // n,
                arc=(a, a + tau / n),
            )
            tube(s, "test-weld", [radial(a, r + 0.002, z + 0.008) for r, z in rows if r > 0.2], 0.011, 7)
            if i == 1:
                for k in range(19):
                    t = 0.037 + 0.05 * k
                    r = 3.361 - 1.542 * t
                    z = 12.488 + t * 1.033
                    for d in (-1, 1):
                        bolt(s, "test-tack", a, r - 0.016, z, 0.016, 0.035, 0.059 * d)
            if not i and j % 4 == 1:
                # Small attachment eyes just above the rolled edge.
                for d in (-1, 1):
                    brace(
                        s,
                        "test-shade",
                        radial(a, 4.156, 11.625, d * 0.071),
                        radial(a, 4.296, 11.796, d * 0.059),
                        0.045,
                        0.068,
                        a,
                        0.013,
                    )
                axle(s, a, 4.287, 11.781, 0.178, 0.035)
            if i == 2:
                # Fluorescent alignment brackets on the crown, following the actual slope.
                a += pi / 12
                for edge in (1.302, 1.112):
                    turn(
                        s,
                        "test-orange",
                        [
                            (edge + 0.025, 13.849 + (1.332 - edge) * 0.359),
                            (edge - 0.025, 13.867 + (1.332 - edge) * 0.359),
                        ],
                        9,
                        arc=(a - 0.077, a + 0.077),
                    )
                turn(
                    s,
                    "test-orange",
                    [(1.324, 13.861), (1.085, 13.947)],
                    5,
                    arc=(a + 0.038, a + 0.081),
                )
    for r, z in (stations[4], stations[6]):
        ring(s, "test-weld", r, z, 0.018, 176)
    for a in (-0.484, 0.948):
        turn(
            s, "test-pink", [(r + 0.006, z + 0.006) for r, z in stations[1:7]], 4, arc=(a - 0.008, a + 0.008)
        )
    for a in (-1.01, 0.828, 2.321):
        tube(
            s,
            "test-shade",
            [(-0.133, 0, 14.702), radial(a, 1.111, 14.32), radial(a, 1.897, 13.459)],
            0.009,
            7,
        )
    pipe(
        s,
        "seal",
        [
            (-0.136, 0, 14.392),
            (0.493, 0, 14.378),
            (0.842, 0.128, 14.291),
            (2.091, 0.626, 13.321),
            (2.4, 1.822, 12.71),
        ],
        0.021,
    )
    finish(s, "sn2-cap", body)
    crown_valve(body, "sn2", (-0.135, 0, 14.13))


def lower_hub(body):
    finishes.update(
        {"sn2-pickled-steel": ("cac6bf", 0.61, 0.405), "sn2-forged-steel": ("b0adac", 0.534, 0.437)}
    )
    s = skin()
    turn(
        s,
        "sn2-pickled-steel",
        [(0, 3.779), (1.202, 3.789), (1.699, 3.862), (2.848, 4.051), (3.611, 4.332), (4.488, 4.778)],
        186,
    )
    turn(s, "test-rolled", [(4.471, 4.888), (4.471, 4.399), (4.493, 4.38), (4.501, 4.381)], 184)
    ring(s, "test-weld", 3.417, 4.263, 0.025, 168)
    for i in range(24):
        a = tau * i / 24
        tube(
            s,
            "test-weld",
            [radial(a, r, z) for r, z in ((1.545, 3.83), (2.822, 4.042), (3.61, 4.322), (4.446, 4.75))],
            0.013,
        )
        plate(s, "test-grey", a, 4.271, 4.462, 0.058, 0.162, 0.412, 0.008)
    finish(s, "sn2-bottom", body)
    s = skin()
    for key, r, z, w in (
        ("test-shade", 1.623, 3.724, 0.198),
        ("sn2-pickled-steel", 1.426, 3.64, 0.133),
        ("test-weld", 1.29, 3.622, 0.122),
        ("sn2-forged-steel", 0.876, 3.539, 0.153),
    ):
        drum(s, key, r, z, z + w, 108, bevel=0.021)
        ring(s, "titanium", r - 0.101, z, 0.014, 108)
    for i in range(36):
        a = i * tau / 36
        bolt(s, "test-weld", a, 1.368, 3.812, 0.067, 0.303, n=10)
        drum(s, "titanium", 0.054, 3.577, 3.658, 6, radial(a, 1.111, 0), 0.006)
        if i % 3 == 0:
            brace(s, "test-shade", radial(a, 1.483, 3.747), radial(a, 2.44, 4.001), 0.087, 0.107, a, 0.02)
    for i in range(3):
        a = i * tau / 3 + 0.206
        at = radial(a, 0.42, 0)
        drum(s, "titanium", 0.217, 3.475, 3.57, 48, at, 0.014)
        drum(s, "sn2-pickled-steel", 0.136, 3.447, 3.49, 32, at, 0.007)
        for k in range(8):
            b = tau * k / 8
            drum(s, "test-weld", 0.023, 3.443, 3.477, 6, (at[0] + 0.174 * sin(b), at[1] - 0.174 * cos(b), 0))
    finish(s, "thrust-boss", body)


def second_tank(root):
    proof_frame(root, -0.771)
    body = node("sn2-tank", root)
    proof_wall(
        body, "sn2", [4.38, 6.205, 7.46, 9.855, 10.679, 11.54], [-0.869, 0.408, 2.801, -2.111, 1.048], 36
    )
    sn2_lid(body)
    lower_hub(body)
    s = skin()
    test_plate(s, -0.836, 8.717, 0.927)
    band(s, "test-grey", 4.513, 8.021, 0.106, 168)
    for i in range(16):
        a = -0.221 + tau * i / 16
        for d in (-1, 1):
            bolt(s, "test-weld", a, 4.479, 9.705, 0.019, 0.052, 0.04 * d)
            bolt(s, "bell-alloy", a, 4.477, 10.972, 0.022, 0.047, 0.056 * d)
        if i % 4 == 0:
            plate(s, "test-pink", a, 4.512, 4.688, 0.138, 0.043, 0.017)
            plate(s, "test-pink", a, 4.513, 4.688, 0.033, 0.134, 0.017)
    for a in (1.432,):
        for d in (-1, 1):
            rod(s, "titanium", radial(a, 4.536, 4.437, 0.051 * d), radial(a, 4.536, 11.411, 0.051 * d), 0.022)
        for j in range(12):
            plate(s, "test-shade", a, 4.526, 4.457 + 0.631 * j, 0.197, 0.033, 0.092, 0.007)
    for a, z, w in ((0.296, 6.99, 0.411), (-0.221, 6.912, 0.542), (0.914, 6.958, 0.74)):
        for d in (-1, 1):
            plate(s, "test-weld", a, 4.509, z + 0.177 * d, w, 0.017, 0.042)
            plate(s, "test-weld", a, 4.509, z, 0.012, 0.346, 0.042, 0.002, w * 0.5 * d)
    finish(s, "sn2-access-cover", body)
