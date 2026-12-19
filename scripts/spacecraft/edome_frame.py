"""Short transfer stand seen under the first elliptical-head tank, June 2022."""

finishes.update(
    {
        "stand-coat": ("323236", 0.556, 0.448),
        "stand-scale": ("524a45", 0.516, 0.514),
        "stand-worn": ("72513f", 0.436, 0.56),
        "stand-oxide": ("904b2a", 0.468, 0.51),
        "stand-primer": ("9e6642", 0.394, 0.548),
    }
)


def edome_stand(root):
    stand = node("test-stand", root)
    s = skin()
    # Deep annular girder with two projecting lips under the rim of the vessel.
    for level in (5.058, 5.322):
        turn(
            s,
            "stand-edge",
            [
                (4.287, level - 0.019),
                (4.608, level - 0.019),
                (4.642, level - 0.014),
                (4.645, level + 0.012),
                (4.635, level + 0.018),
                (4.294, level + 0.018),
                (4.278, level + 0.012),
                (4.278, level - 0.013),
                (4.287, level - 0.019),
            ],
            192,
            smooth=False,
        )
    band(s, "stand-coat", 4.483, 5.19, 0.263, 192)
    band(s, "test-black", 4.452, 5.19, 0.26, 192)
    for z in (5.082, 5.299):
        ring(s, "stand-scale", 4.483, z, 0.011, 192)
    finish(s, "edome-cradle", stand)

    pitch = tau / 8
    start = 0.056
    legs = node("edome-posts", stand)
    s = skin()
    # Independent circular feet below the lower chords. Open bottom with
    # a stepped flange, cap plate and exposed anchor sockets.
    at = radial(0, 4.373, 0)
    turn(
        s,
        "stand-worn",
        [(0.332, 0.023), (0.324, 0.084), (0.307, 0.269), (0.309, 1.28), (0.318, 1.335)],
        80,
        at,
    )
    turn(s, "stand-scale", [(0.314, 1.32), (0.278, 1.32), (0.278, 0.016), (0.315, 0.016)], 80, at)
    turn(
        s,
        "stand-scale",
        [(0.28, 0), (0.393, 0), (0.41, 0.008), (0.41, 0.027), (0.402, 0.036), (0.315, 0.036)],
        80,
        at,
        smooth=False,
    )
    for z in (0.045, 1.287):
        ring(s, "stand-primer", 0.317, z, 0.012, 72, at=at)
    drum(s, "stand-coat", 0.388, 1.31, 1.361, 64, at, 0.01)
    for i in range(12):
        a = tau * i / 12
        x, y, z = radial(a, 0.358, 0)
        drum(s, "engine-alloy", 0.019, 0.035, 0.038, 16, (x, y - 4.373, 0))
        drum(s, "test-black", 0.014, 0.035, 0.039, 14, (x, y - 4.373, 0))
    for side in (-1, 1):
        # Two cap plates and a recessed web give the posts an actual I section.
        plate(s, "stand-coat", 0, 4.37 + side * 0.164, 3.346, 0.349, 3.391, 0.033, 0.007)
        plate(s, "stand-edge", 0, 4.375 + side * 0.158, 5.189, 0.029, 0.246, 0.298, 0.005, side * 0.212)
        plate(s, "stand-scale", 0, 4.373 + side * 0.091, 1.509, 0.027, 0.248, 0.232, 0.005, side * 0.195)
    plate(s, "stand-coat", 0, 4.369, 3.348, 0.055, 3.389, 0.337, 0.009)
    plate(s, "stand-scale", 0, 4.556, 4.772, 0.12, 0.106, 0.018, 0.003)
    plate(s, "stand-coat", 0, 4.566, 4.772, 0.091, 0.087, 0.008, 0.001)
    for z in (1.685, 5.008):
        plate(s, "stand-edge", 0, 4.351, z, 0.412, 0.06, 0.413, 0.009)
        for d in (-1, 1):
            for t in (-1, 1):
                drum(
                    s,
                    "stand-scale",
                    0.021,
                    z - 0.039,
                    z + 0.039,
                    6,
                    radial(0, 4.348 + 0.139 * t, 0, 0.16 * d),
                )
    post = finish(s, "edome-post-1", legs, az=start)

    bays = node("edome-trusses", stand)
    s = skin()
    half = pitch / 2
    r = 4.373 * cos(half)
    extent = 4.373 * sin(half)
    for z in (1.368, 1.658):
        plate(s, "stand-edge", 0, r, z, 2 * extent, 0.032, 0.345, 0.009)
    plate(s, "stand-coat", 0, r, 1.51, 2 * extent, 0.287, 0.038, 0.009)
    for dx in (0, 0.404, -0.404, extent - 0.285, -extent + 0.285):
        plate(s, "stand-scale", 0, r, 1.515, 0.02, 0.264, 0.305, 0.004, dx)
    for side in (-1, 1):
        x0 = side * 0.092
        x1 = side * (extent - 0.277)
        # Inverted pair, ending at a gusset welded to each chord.
        brace(s, "stand-coat", radial(0, r, 1.673, x0), radial(0, r, 4.999, x1), 0.292, 0.31)
        for d in (-1, 1):
            brace(
                s,
                "stand-edge",
                radial(0, r + d * 0.153, 1.658, x0),
                radial(0, r + d * 0.153, 5.01, x1),
                0.336,
                0.025,
                b=0.004,
            )
        # The upper gussets show through the uprights as oxidized triangular plates.
        for d in (-1, 1):
            pts = [
                (side * (extent - 0.91), 5.032),
                (side * (extent - 0.414), 4.11),
                (side * (extent - 0.252), 5.032),
            ]
            rows = [[radial(0, r + d * 0.176 + t, z, x) for x, z in pts] for t in (0.012, -0.012)]
            loft(
                s,
                "stand-primer" if d == 1 else "stand-worn",
                [row[::-side] for row in rows],
                caps=True,
                smooth=False,
            )
        for j in range(3):
            plate(s, "stand-scale", 0, 4.53, 5.189, 0.024, 0.241, 0.199, 0.003, side * (0.178 + 0.307 * j))
        plate(s, "stand-coat", 0, r, 1.762, 0.198, 0.173, 0.371, 0.01, x0)
    bay = finish(s, "edome-truss-1", bays, az=start + half)
    for j in range(1, 8):
        linked(post, legs, "edome-post-" + str(j + 1)).rotation_euler.z = start + j * pitch
        linked(bay, bays, "edome-truss-" + str(j + 1)).rotation_euler.z = start + (j + 0.5) * pitch

    # One outboard truss, only on the side facing the transporter in the rollout image.
    s = skin()
    for d in (-1, 1):
        x = d * 0.621
        plate(s, "stand-oxide", 0, 5.177, 5.166, 0.196, 0.284, 2.304, 0.01, x)
        plate(s, "stand-worn", 0, 5.192, 5.016, 0.225, 0.022, 2.315, 0.003, x)
        brace(s, "stand-oxide", radial(0, 4.031, 1.504, x), radial(0, 6.201, 5.021, x), 0.142, 0.129)
        plate(s, "stand-oxide", 0, 4.078, 1.534, 0.162, 0.248, 0.927, 0.008, x)
        for r0, z0 in ((6.1, 4.963), (4.184, 1.774)):
            plate(s, "stand-oxide", 0, r0, z0, 0.17, 0.236, 0.281, 0.006, x)
            axle(s, 0, r0, z0, 0.209, 0.041, "stand-worn", x)
        for r0 in (4.959, 5.905):
            plate(s, "stand-worn", 0, r0, 5.397, 0.102, 0.242, 0.119, 0.01, x)
            plate(s, "stand-coat", 0, r0, 5.521, 0.237, 0.036, 0.297, 0.006, x)
        rod(s, "stand-edge", radial(0, 4.557, 4.998, x), radial(0, 4.461, 1.643, x), 0.01)
    plate(s, "stand-oxide", 0, 6.301, 5.156, 1.458, 0.298, 0.126, 0.016)
    plate(s, "stand-oxide", 0, 5.219, 5.14, 1.214, 0.139, 0.159, 0.009)
    finish(s, "edome-orange-outrigger", stand, az=1.65)
    return stand
