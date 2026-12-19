"""Instrumentation and the asymmetric port doubler visible on TT16."""


def tt16_face(parent):
    z0 = 8.277
    s = skin()
    # Repeat the heat discolouration around, but never over, the opening.
    for j in range(4):
        w, h = 0.415 + 0.044 * j, 0.337 + 0.046 * j
        for k in range(20 + 2 * j):
            a = (k + 0.11 * (j % 2)) * tau / (20 + 2 * j)
            x = w * cos(a)
            z = z0 + h * sin(a)
            span = 0.067 if j % 2 else 0.062
            plate(s, "tt16-spot", x / 4.5, 4.503, z, span, 0.021, 0.012, 0.005)
            plate(s, "test-weld", x / 4.5, 4.512, z, span * 0.67, 0.013, 0.009, 0.004)
    for i in range(16):
        h = z0 + 0.067 * (i - 7.5)
        for d in (-1, 1):
            width = 0.675 - 0.054 * max(0, abs(i - 7.5) - 4)
            plate(s, "test-tack", d * width / 4.5, 4.504, h, 0.091, 0.024, 0.017, 0.005)
    for z in (z0 - 0.57, z0 + 0.57):
        for i in range(9):
            plate(s, "tt16-spot", (i - 4) * 0.025, 4.504, z, 0.075, 0.023, 0.013, 0.005)
    finish(s, "tt16-port-surround", parent)


def tt16_valves(parent):
    s = skin()
    for deg, h, k in ((-44.63, 7.742, 1.0), (-11.835, 8.419, 0.815)):
        a = deg * pi / 180

        def v(x, r, z):
            return radial(a, r, h + z * k, x * k)

        for mat, r, size, l in (
            ("tt16-flash", 4.49, 0.172, 0.044),
            ("tt16-load", 4.533, 0.121, 0.074),
            ("titanium", 4.582, 0.085, 0.098),
            ("tt16-lip", 4.661, 0.065, 0.052),
            ("tt16-shackle", 4.696, 0.036, 0.113),
        ):
            bolt(s, mat, a, r, h, size * k, l, n=36)
        for i in range(8):
            t = tau * i / 8
            x = 0.144 * k * cos(t)
            bolt(s, "tt16-spot", a, 4.526, h + 0.144 * k * sin(t), 0.018, 0.022, x)
        for i in range(4):
            t = tau * i / 4 + 0.24
            rod(s, "test-blue", v(0, 4.793, 0), v(0.18 * cos(t), 4.793, 0.18 * sin(t)), 0.017, 10)
        tube(
            s,
            "test-blue",
            [v(0.17 * cos(t), 4.798, 0.17 * sin(t)) for t in circle(0, tau, 48)],
            0.022 * k,
            12,
        )
        bolt(s, "tt16-shackle", a, 4.797, h, 0.039, 0.037)
        pipe(
            s,
            "titanium",
            [v(0, 4.635, 0.061), v(0, 4.634, 0.346), v(0.119, 4.583, 0.422), v(0.117, 4.492, 0.461)],
            0.019,
        )
        for d in (-1, 1):
            plate(s, "tt16-marker", a, 4.511, h + 0.524 * k, 0.035, 0.235 * k, 0.016, 0.004, d * 0.19 * k)
        plate(s, "tt16-marker", a, 4.512, h + 0.644 * k, 0.409 * k, 0.043, 0.017, 0.004)
    finish(s, "tt16-side-valves", parent)

    s = skin()
    for deg, h in ((-48, 6.798), (-38, 6.798), (-46, 6.184), (-40, 6.184), (55.685, 6.805), (61.77, 6.805)):
        a = pi * deg / 180
        for r, w, d, mat in (
            (4.509, 0.142, 0.114, "tt16-shackle"),
            (4.62, 0.11, 0.039, "tt16-rope"),
            (4.656, 0.059, 0.02, "tt16-load"),
        ):
            bolt(s, mat, a, r, h, w, d, n=32)
        for k in range(6):
            t = k * tau / 6
            bolt(s, "test-black", a, 4.617, h + 0.125 * sin(t), 0.012, 0.022, 0.125 * cos(t))
    finish(s, "tt16-taps", parent)
    s = skin()
    for a, h in ((-0.469, 5.392), (0.74, 4.012)):
        plate(s, "tt16-spot", a, 4.52, h, 0.426, 0.6, 0.07, 0.013)
        plate(s, "copper", a, 4.565, h, 0.367, 0.546, 0.055, 0.012)
        plate(s, "tt16-lip", a, 4.6, h + 0.041, 0.286, 0.396, 0.055, 0.017)
        for d in (-1, 1):
            for z in (-0.221, 0.221):
                bolt(s, "tt16-dull", a, 4.592, h + z, 0.024, 0.033, d * 0.131)
        pipe(
            s,
            "tt16-rope",
            [
                radial(a, 4.579, h - 0.208),
                radial(a, 4.636, h - 0.376),
                radial(a + 0.026, 4.693, h - 0.449),
                radial(a + 0.043, 4.505, h - 0.489),
            ],
            0.016,
        )
    for z in (0.844, 8.251):
        band(s, "tt16-lip", 4.517, z, 0.051, 36, (0.44, 1.041))
        for j in range(4):
            a = 0.44 + j * 0.197
            plate(s, "tt16-load", a, 4.517, z, 0.07, 0.281, 0.079, 0.012)
            for d in (-1, 1):
                bolt(s, "titanium", a, 4.546, z + d * 0.099, 0.015, 0.033)
    finish(s, "tt16-gauges", parent)
