"""TT17 angled stubs, oval seats and the base band visible during rollout."""


def b181_arms(parent, fixture):
    s = skin()
    z = 10.736
    # A faired doubler and rectangular cleats frame the oval socket on each lug.
    b18_reinforce(s, 0, z, 0.611, 4)
    for r, w, h, d, mat in (
        (4.529, 1.124, 1.386, 0.144, "b18-doubler"),
        (4.592, 1.013, 1.345, 0.103, "b18-side"),
        (4.65, 0.947, 1.187, 0.086, "b18-pad"),
    ):
        plate(s, mat, 0, r, z, w, h, d, 0.04)
    for side in (-1, 1):
        plate(s, "b18-milled", 0, 4.665, z, 0.128, 1.394, 0.16, 0.024, 0.511 * side)
        for i in range(7):
            bolt(s, "b18-iris", 0, 4.728, z + 0.185 * (i - 3), 0.037, 0.042, 0.513 * side)
        plate(s, "b18-side", 0, 4.686, z + 0.743, 0.167, 0.413, 0.198, 0.012, 0.299 * side)
        bolt(s, "b18-safety", 0, 4.753, z + 0.892, 0.064, 0.068, 0.299 * side, n=22)
        # Short straps and turnbuckles hanging below the support frame.
        r = 4.544
        plate(s, "b18-weld", 0, 4.521, z - 1.06, 0.065, 0.992, 0.068, 0.011, 0.518 * side)
        for c in (z - 0.762, z - 1.331):
            bolt(s, "b18-milled", 0, r, c, 0.054, 0.076, 0.518 * side, n=12)
        rod(s, "b18-doubler", (0.518 * side, -4.592, z - 0.782), (0.518 * side, -4.592, z - 1.347), 0.024, 12)
        bolt(s, "b18-pad", 0, 4.738, z + 0.819, 0.021, 0.062, 0.299 * side)
    path = []
    for r, w, h in (
        (4.673, 0.482, 0.559),
        (4.728, 0.459, 0.542),
        (4.776, 0.436, 0.526),
        (4.783, 0.347, 0.441),
        (4.757, 0.323, 0.414),
        (4.69, 0.314, 0.402),
    ):
        path.append([(w * cos(t), -r, z + h * sin(t)) for t in circle(0, tau, 84)[:-1]])
    loft(s, "b18-milled", path)
    for j in range(18):
        t = tau * j / 18
        bolt(s, "b18-iris", 0, 4.763, z + 0.481 * sin(t), 0.021, 0.035, 0.391 * cos(t), 8)
    for d in (-1, 1):
        plate(s, "b18-iris", 0, 4.782, z - 0.432, 0.139, 0.421, 0.431, 0.013, d * 0.217)
        brace(
            s,
            "b18-side",
            (d * 0.212, -4.761, z - 0.162),
            (d * 0.217, -4.966, z - 0.381),
            0.135,
            0.087,
            b=0.013,
        )
    axle(s, 0, 4.879, z - 0.452, 0.671, 0.089, "b18-doubler")
    b18_repeat(s, parent, "tt17-lugs", 5)
    s = skin()
    plate(s, "b18-pad", 0, 4.771, z, 0.347, 0.467, 0.161, 0.028)
    for sign in (-1, 1):
        plate(s, "b18-oxide", 0, 4.923, z + 0.091, 0.073, 0.81, 0.754, 0.031, sign * 0.145)
        brace(
            s,
            "b18-pad",
            (sign * 0.145, -4.798, z + 0.454),
            (sign * 0.145, -5.322, z + 0.088),
            0.082,
            0.139,
            b=0.014,
        )
    for r in (4.798, 5.158):
        axle(s, 0, r, z + 0.132, 0.407, 0.062, "titanium")
    # The clevis pin carries a blue sloping link. Keep the pin on the
    # barrel so the socket remains legible with the transport links off.
    axle(s, 0, 5.22, z - 0.182, 0.416, 0.083, "b18-side")
    sleeve = (
        ("b18-milled", 0, 0.091, 1.2),
        ("b18-strap", 0.08, 0.731, 1.046),
        ("b18-strap", 0.71, 0.784, 1.149),
        ("b18-crown", 0.782, 0.963, 0.69),
        ("b18-strap", 0.934, 1, 1.065),
    )
    sleeved(s, (0, -5.22, z - 0.182), (0, -5.595, z - 1.241), 0.084, sleeve)
    axle(s, 0, 5.595, z - 1.239, 0.247, 0.075, "b18-strap")
    pipe(
        s,
        "b18-pad",
        [
            (0.122, -4.812, z - 0.531),
            (0.124, -5.103, z - 0.626),
            (0.084, -5.391, z - 1.058),
            (0.035, -5.509, z - 0.986),
        ],
        0.024,
        10,
    )
    b18_repeat(s, fixture, "tt17-braces", 5)


def b181_taps(parent):
    s = skin()
    h = 1.981
    for k, r, sz, l in (
        ("b18-crown", 4.493, 0.169, 0.04),
        ("b18-iris", 4.525, 0.141, 0.037),
        ("b18-doubler", 4.559, 0.124, 0.032),
        ("b18-oxide", 4.575, 0.097, 0.023),
    ):
        bolt(s, k, 0, r, h, sz, l, n=36)
    for j in range(8):
        a = tau * j / 8
        bolt(s, "titanium", 0, 4.542, h + 0.145 * sin(a), 0.012, 0.026, 0.145 * cos(a))
    collars = b18_repeat(s, parent, "tt17-inspection-sockets", 40)
    for collar in collars.children:
        if collar["part"] in (
            "tt17-inspection-sockets-1",
            "tt17-inspection-sockets-2",
            "tt17-inspection-sockets-3",
            "tt17-inspection-sockets-4",
        ):
            collar.location.z = -0.163
    s = skin()
    for i, a in enumerate((-0.098, 0.238, 0.458, -1.221, 1.876, 2.272, 3.148, 4.605)):
        h = (1.161, 1.127, 1.261)[i] if i < 3 else 1.336
        for r, sz, l, k in (
            (4.486, 0.218, 0.081, "b18-doubler"),
            (4.559, 0.191, 0.112, "b18-iris"),
            (4.652, 0.146, 0.061, "b18-milled"),
            (4.711, 0.101, 0.071, "b18-pad"),
        ):
            bolt(s, k, a, r, h, sz, l, n=36)
        for d in (-1, 1):
            plate(s, "test-weld", a, 4.548, h + 0.117, 0.044, 0.523, 0.12, 0.011, d * 0.223)
        if i in (3, 6):
            bolt(s, "b18-safety", a, 4.767, h, 0.113, 0.052, n=32)
        for j in range(10):
            t = tau * j / 10
            bolt(s, "b18-crown", a, 4.659, h + 0.166 * sin(t), 0.019, 0.036, 0.166 * cos(t))
    for k in (1, 39):
        a = k * tau / 40
        z = 1.818 if k == 1 else 1.981
        bolt(s, "b18-safety", a, 4.593, z, 0.094, 0.091, n=24)
    pipe(
        s,
        "b18-side",
        [
            radial(-0.098, 4.71, 1.162),
            radial(-0.059, 4.744, 1.402),
            radial(-0.039, 4.608, 1.613),
            radial(0, 4.599, 1.814),
        ],
        0.031,
        12,
    )
    for i in (1, 3):
        a = i * tau / 40
        pipe(
            s,
            "b18-crown",
            [
                radial(a, 4.586, 1.818),
                radial(a - 0.016, 4.705, 1.678),
                radial(a + 0.048, 4.681, 1.529),
                radial(a + 0.037, 4.524, 1.225),
            ],
            0.031,
            12,
        )
        for d in (-1, 1):
            bolt(s, "b18-side", a, 4.502, 1.824, 0.051, 0.133, d * 0.233, n=16)
    finish(s, "tt17-plugs", parent)
    s = skin()
    for d in (-1, 1):
        plate(s, "b18-milled", 0, 4.506, 0.936, 0.071, 0.331, 0.053, 0.009, d * 0.108)
        for z in (0.833, 1.044):
            bolt(s, "b18-iris", 0, 4.528, z, 0.021, 0.028, d * 0.107)
    b18_repeat(s, parent, "tt17-clips", 20, pi / 20)
