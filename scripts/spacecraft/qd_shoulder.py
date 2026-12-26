"""The shoulder and steelwork on the Pad 2 Ship Quick Disconnect.
Z zero is the shoulder's foot. X and Y in these functions are relative
to the vertical rotary union on the west side of the tower, in metres.
"""

SQD_SLEW = -1.291
SQD_PIN = (-4.44, 12.885, 0)
SQD_PORT = (9.796, -31.5, 8.083)


def sqd_shoulder(pivot):
    s = skin()
    # Stationary saddle, two split bearing keepers and a vertical service riser.
    for z in (0.237, 8.804):
        sb_line(s, "sb-primer", (0.032, 0, z), (3.71, 0, z), 1.493, 0.474)
        for i in range(2):
            v = 1 if i == 0 else -1
            sb_line(s, "sb-flange", (0.692, v * 0.557, z), (3.742, v * 2.241, z), 0.421, 0.456)
            sb_box_joint(s, 3.522, v * 2.233, z + 0.044, 0.757, 1.418, 0.518)
        for r, h, d, k in (
            (1.258, 0, 0.419, "sb-primer"),
            (1.114, 0.272, 0.143, "sb-rail"),
            (0.89, 0.382, 0.137, "sb-shadow"),
        ):
            drum(s, k, r, z + h - d / 2, z + h + d / 2, 80, bevel=0.027)
        for i in range(36):
            x, y, _ = radial(i * tau / 36, 0.985, 0)
            drum(s, "sb-shadow", 0.073, z + 0.341, z + 0.38, 16, (x, y, 0))
            drum(s, "sb-cap", 0.049, z + 0.373, z + 0.438, 6, (x, y, 0))
        for j in range(16):
            a = j * tau / 16
            sb_line(s, "sb-shoe", radial(a, 1.041, z + 0.1), radial(a, 0.648, z + 0.452), 0.089, 0.164)
    for v in (-1, 1):
        x = 1.974
        sb_line(s, "sb-primer", (x, v * 1.397, 0.228), (x, v * 1.397, 8.928), 0.632, 0.681)
        sb_line(s, "sb-shoe", (0.839, v * 0.552, 8.69), (x, v * 1.397, 0.719), 0.392, 0.441)
        for i in range(2):
            sb_line(
                s,
                "sb-flange",
                (x, v * 1.397, 0.316 + i * 4.223),
                (x, -v * 1.397, 4.539 + i * 4.223),
                0.319,
                0.348,
            )
    drum(s, "sb-flange", 0.744, 0.014, 9.64, 96, bevel=0.062)
    for h in (0.983, 1.66, 3.859, 4.115, 6.911, 8.184, 9.26):
        drum(s, "sb-rail", 0.816, h - 0.075, h + 0.075, 80, bevel=0.016)
    for dx in (0, 1, 2):
        x = 1.223 + 0.313 * dx
        pipe(
            s,
            "sb-cap",
            [
                (2.021, -0.734 + dx * 0.454, 0.601),
                (x, -0.734 + dx * 0.454, 0.601),
                (x, -0.734 + dx * 0.454, 7.832),
                (x, 0.718 + dx * 0.221, 9.583),
                (0.67, 0.718 + dx * 0.221, 9.583),
            ],
            0.163,
            24,
        )
        for z in circle(1.45, 7.48, 8):
            ring(s, "sb-flange", 0.172, z, 0.031, 28, 8, (x, -0.734 + dx * 0.454, 0))
    sb_walk(s, 1.834, 1.743, 9.154, 2.835, 0.983, "bl")
    sb_ladder(s, 1.632, -1.946, 0.476, 8.453, 0.618)
    finish(s, "sqd-tower-saddle", pivot)
    # The dark gear skirt reads separately from the exposed slew ring.
    s = skin()
    drum(s, "sb-shadow", 1.051, 9.204, 9.558, 96, bevel=0.023)
    for j in range(76):
        plate(s, "sb-shoe", j * tau / 76, 1.074, 9.375, 0.054, 0.271, 0.162, 0.011)
    for z in (9.173, 9.592):
        ring(s, "sb-primer", 1.072, z, 0.061, 96, 8)
    drum(s, "sb-warm", 0.903, 9.574, 9.781, 80, bevel=0.069)
    sb_bolts(s, (-0.657, 0, 9.78), (0.657, 0, 9.78), 6, 0.054, 0.08)
    finish(s, "sqd-slew-ring", pivot)


def sqd_truss(boom):
    # Each station gives the plan position, direction across the deck,
    # half-width, bottom and top chord heights. The last bays turn toward +X.
    banks = [
        (0, -1.275, 0, 1.459, 1.217, 8.046),
        (0.014, -4.543, 0, 1.768, 1.653, 7.868),
        (0.056, -8.276, 0.011, 1.899, 2.22, 7.697),
        (0.121, -11.912, 0.023, 1.949, 2.854, 7.479),
        (0.383, -16.453, 0.122, 1.994, 3.407, 7.212),
        (1.486, -20.223, 0.491, 1.904, 4.045, 6.938),
        (3.832, -23.293, 1.123, 1.735, 4.658, 6.654),
        (6.781, -24.385, 1.523, 1.597, 4.768, 6.528),
        (9.672, -24.385, pi / 2, 1.539, 4.768, 6.528),
        (11.59, -24.385, pi / 2, 1.539, 4.768, 6.528),
    ]
    s = skin()
    for h in (1.217, 8.046):
        drum(s, "sb-primer", 1.02, h - 0.413, h + 0.413, 72, bevel=0.063)
        for u in (-1, 1):
            sb_line(s, "sb-flange", (0.574 * u, -0.189, h), (1.451 * u, -1.334, h), 0.512, 0.681)
            ring(s, "sb-rail", 0.966, h + u * 0.416, 0.046, 74, 8)

    def point(i, d, up, b=0):
        x, y, a, w, lo, hi = banks[i]
        return (x + d * w * cos(a), y + d * w * sin(a), (hi if up else lo) + b)

    for i in range(len(banks)):
        w = 0.416 if i < 6 else 0.267
        for up in (False, True):
            sb_line(s, "sb-shoe", point(i, 1, up), point(i, -1, up), w, w * 1.031)
        for d in (-1, 1):
            sb_line(s, "sb-primer", point(i, d, False), point(i, d, True), w, w)
            if i:
                sb_line(s, "sb-primer", point(i - 1, d, False), point(i, d, False), w * 1.041, w * 1.117)
                sb_line(s, "sb-primer", point(i - 1, d, True), point(i, d, True), w * 1.114, w * 1.273)
                sb_line(
                    s, "sb-flange", point(i - 1, d, i % 2 == 1), point(i, d, i % 2 == 0), w * 0.793, w * 0.922
                )
                if i < 6:
                    sb_line(s, "sb-shadow", point(i - 1, d, False), point(i, -d, True), w * 0.574, w * 0.632)
                sb_line(s, "sb-flange", point(i - 1, d, False), point(i, -d, False), w * 0.462, w * 0.655)
                sb_line(s, "sb-shoe", point(i - 1, d, True), point(i, -d, True), w * 0.58, w * 0.65)
                a = banks[i][2]
                for high in (False, True):
                    x, y, z = point(i, d, high)
                    box(s, "sb-flange", (x, y, z), (w + 0.094, w * 1.687, w * 1.483), a, bevel=0.028)
                    for u in (-1, 1):
                        for v in (-1, 1):
                            p = (x + v * w * 0.517 * sin(a), y - v * w * 0.517 * cos(a), z + u * w * 0.482)
                            t = Vector((d * cos(a), d * sin(a), 0))
                            rod(
                                s,
                                "sb-rail",
                                Vector(p) + t * (w * 0.5 + 0.034),
                                Vector(p) + t * (w * 0.5 + 0.083),
                                0.039,
                                6,
                            )
            if i + 1 < len(banks):
                # Leave an opening in the forward guard beside the sliding coupler.
                if i < 7 or d > 0:
                    sb_guard(
                        s,
                        point(i, 0.964 * d, True, 0.389),
                        point(i + 1, 0.964 * d, True, 0.389),
                        gap=1.175,
                        high=1.031,
                    )
                sb_line(
                    s, "sb-primer", point(i, d, True, 0.276), point(i + 1, d, True, 0.276), 0.161, 0.229, True
                )
        if i:
            for j in range(21):
                t = (j + 0.5) / 21
                p1, p2 = Vector(point(i - 1, -0.947, True, 0.334)), Vector(point(i - 1, 0.947, True, 0.334))
                q1, q2 = Vector(point(i, -0.947, True, 0.334)), Vector(point(i, 0.947, True, 0.334))
                sb_line(s, "sb-rail", p1.lerp(q1, t), p2.lerp(q2, t), 0.047, 0.084)
            for v in circle(-0.9, 0.9, 14):
                sb_line(s, "sb-warm", point(i - 1, v, True, 0.26), point(i, v, True, 0.26), 0.034, 0.091)
    sb_guard(s, point(-1, -0.124, True, 0.389), point(-1, 1, True, 0.389), 1.21)
    # Raking, lower tension member of the shoulder.
    for d in (-1, 1):
        sb_line(s, "sb-flange", point(0, d, False), point(2, d, False), 0.259, 0.29)
    # The double lower stay forms a slim, uninterrupted diagonal in the
    # telephoto side view. Stiffen the bend at the outboard end.
    for d in (-1, 1):
        sb_line(s, "sb-primer", point(0, d, 0.0, -0.336), point(5, d, 0.0, -0.218), 0.185, 0.234, True)
        for j in (1, 2, 3, 4):
            sb_line(s, "sb-flange", point(j, d, False), point(j, d, False, -0.32), 0.189, 0.23)
    finish(s, "sqd-knee", boom)
