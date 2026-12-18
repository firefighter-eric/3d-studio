"""Three-ring payload barrel. Tangential coordinates wrap a real hole in the skin."""

DOOR_Z = 34.61
HALF_STRAIGHT = 4.115
FRAME_HALF = 5.11


def door_ring(radius, offset, rectangle=False):
    # Consecutive long chords are short enough to follow the steel hoop.
    r = 4.5 + offset
    row = []
    for d in (1, -1):
        for x in circle(-HALF_STRAIGHT, HALF_STRAIGHT, 68)[:-1]:
            row.append(radial(pi + d * x / 4.5, r, DOOR_Z - d * radius))
        for angle in circle(-pi / 2, pi / 2, 44)[:-1]:
            w = HALF_STRAIGHT
            c = cos(angle)
            h = sin(angle)
            if rectangle:
                k = max(c, abs(h))
                c /= k
                h /= k
            row.append(radial(pi + d * (w + radius * c) / 4.5, r, DOOR_Z + d * radius * h))
    return row


def racetrack(parent):
    s = skin()
    # Two side sectors and an annulus from the surrounding steel to the lip.
    # All other leeward rings stop above or below the payload opening.
    lo, hi = DOOR_Z - 0.995, DOOR_Z + 0.995
    arc = pi * 0.491, pi * 1.509
    rolled_bands(s, 0.012, lo, 18, arc)
    rolled_bands(s, hi, 52.1 - workshop["forebody"], 2, arc)
    for a, b in ((arc[0], pi - FRAME_HALF / 4.5), (pi + FRAME_HALF / 4.5, arc[1])):
        band(s, "steel-C", 4.5, DOOR_Z, hi - lo, 44, (a, b))
    rim = door_ring(0.995, 0, True)
    for mat, radius, depth in (
        ("steel-C", 0.812, 0.003),
        ("weld", 0.784, 0.006),
        ("steel-B", 0.76, 0.029),
        ("steel-B", 0.595, 0.031),
        ("weld", 0.565, 0.034),
        ("rim", 0.504, 0.035),
        ("steel-A", 0.482, 0.022),
        ("titanium", 0.476, -0.103),
        ("seal", 0.471, -0.146),
    ):
        edge = door_ring(radius, depth)
        if depth < 0:
            # Undercut along the slide direction. Concentric returns pinch
            # the ends of a rigid panel as it pulls back into the cabin.
            edge = [(x * 4.52 / (4.5 + depth), y, z) for x, y, z in edge]
        loft(s, mat, [rim, edge])
        rim = edge
    finish(s, "open-payload-slot", parent)
    s = skin()
    for d in (-1, 1):
        for z in (0.595, 0.697):
            for j in range(55):
                t = (j - 27) * 0.033
                bolt(s, "weld", pi + t, 4.528, DOOR_Z + d * z, 0.016, 0.012, n=8)
        for row in (0.592, 0.699):
            for a in circle(-pi * 0.5, pi * 0.5, 21):
                t = (HALF_STRAIGHT + row * cos(a)) / 4.5
                bolt(s, "seam", pi + d * t, 4.526, DOOR_Z + d * row * sin(a), 0.022, 0.016, n=8)
    finish(s, "door-doubler-fasteners", parent)

    # Keep interior flanges and stiffeners on the moving panel. Split the
    # long central web into strips instead of capping a curved loop flat.
    s = skin()
    loft(s, "spring-steel", [door_ring(0.459, -0.133), door_ring(0.459, -0.022), door_ring(0.441, -0.004)])
    for offset, mat in ((-0.004, "steel-B"), (-0.133, "titanium")):
        edge = door_ring(0.441, offset)
        rows = [edge[:69], edge[112:181][::-1]]
        loft(s, mat, rows if offset > -0.01 else rows[::-1], False)
        for sign, section in ((1, edge[68:113]), (-1, edge[180:] + edge[:1])):
            base = radial(pi + sign * HALF_STRAIGHT / 4.5, 4.5 + offset, DOOR_Z)
            arc = section if offset > -0.01 else section[::-1]
            loft(s, mat, [arc, [base]], False)
    band(s, "steel-A", 4.328, DOOR_Z, 0.098, 88, (pi - 0.951, pi + 0.951))
    for i in range(-8, 9):
        plate(s, "steel-A", pi + 0.109 * i, 4.341, DOOR_Z, 0.052, 0.866, 0.077, 0.014)
    finish(s, "sliding-payload-door", parent)
