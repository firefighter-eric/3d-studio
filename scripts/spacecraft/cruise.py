"""Cruise configuration based on the September 2016 Jupiter and Saturn plates."""

finishes.update(
    {
        "pv-ink": ("152649", 0.44, 0.285),
        "pv-cobalt": ("223d76", 0.53, 0.241),
        "pv-sapphire": ("1b3064", 0.46, 0.28),
        "pv-foil": ("415784", 0.269, 0.392),
        "pv-graphite": ("2c4166", 0.321, 0.347),
        "pv-trace": ("7884a5", 0.765, 0.302),
        "pv-tape": ("1b2030", 0.27, 0.305),
    }
)


def cruise_fan(parent):
    # A fan is an array of alternating planes sharing radial fold lines.
    # Opposite sides carry blue cells and a continuous backing membrane.
    s = skin()
    # Fit the four visible fan tips against the two SpaceX illustrations.
    # Both fans open nearly normal to the ship's longitudinal axis.
    rise = 28.5 * pi / 180
    rake = -1.25 * pi / 180
    twist = -2.04 * pi / 180
    u = Vector((cos(rise) * cos(rake), sin(rake), sin(rise) * cos(rake)))
    v = Vector(
        (
            -sin(rise) * cos(twist) - cos(rise) * sin(rake) * sin(twist),
            cos(rake) * sin(twist),
            cos(rise) * cos(twist) - sin(rise) * sin(rake) * sin(twist),
        )
    )
    normal = u.cross(v)
    spans = 14
    length = 37.4

    def line(j):
        a = (j - 7) * 20.1 * pi / 1260
        return u * cos(a) + v * sin(a) + normal * (0.012 if j % 2 else -0.001)

    count = 0
    for j in range(spans):
        a, b = line(j), line(j + 1)
        n = a.cross(b).normalized()

        def cell(t0, t1, d0, d1, h, key, reverse=False):
            start = len(s["v"])
            # Radial first, then towards the neighbouring rib.
            s["v"].extend(
                tuple(a.lerp(b, t) * d + n * h) for t, d in ((t0, d0), (t0, d1), (t1, d1), (t1, d0))
            )
            face(s, key, [start + i for i in ([3, 2, 1, 0] if reverse else [0, 1, 2, 3])])

        cell(0, 1, 0.772, length, 0, "pv-graphite" if j % 2 else "pv-foil", True)
        cell(0, 1, 0.772, length, 0.011, "pv-tape")
        for k in range(78):
            d0 = 2.082 + k * 0.451
            cols = 1 + int(d0 * 0.13)
            for col in range(cols):
                trim = min(0.075, 0.015 / (0.059 * d0))
                low = col / cols + trim
                high = (col + 1) / cols - trim
                cell(
                    low,
                    high,
                    d0,
                    d0 + 0.432,
                    0.024,
                    ("pv-ink", "pv-cobalt", "pv-sapphire")[(j + k // 13 + int(col == 0)) % 3],
                )
                mid = (low + high) * 0.5
                strip = 0.007 / (0.059 * d0)
                cell(mid - strip, mid + strip, d0 + 0.009, d0 + 0.428, 0.028, "pv-trace")
                count += 1
                if k % 13 == 0:
                    cell(low, high, d0 - 0.015, d0 - 0.003, 0.022, "pv-trace")
        for d in (4.322, 10.156, 16.023, 21.889, 27.756, 33.619):
            cell(0.001, 0.999, d, d + 0.056, -0.008, "pv-trace", True)
        # Reinforce the outer edge and close the narrow gap between skins.
        rod(s, "carbon", a * length, b * length, 0.047, 10)
        rod(s, "pv-trace", a * (length - 0.148), b * (length - 0.148), 0.024, 8)
        for edge in (a, b):
            rod(s, "pv-tape", edge * 0.891, edge * length, 0.026, 8)
    for j in range(spans + 1):
        edge = line(j)
        rod(s, "carbon-satin", edge * 0.247, edge * length, 0.052 if j % 2 == 0 else 0.039, 10)
        if j % 2 == 0:
            for d in (1.114, 10.124, 21.882, 33.59, 37.313):
                rod(s, "titanium", edge * (d - 0.076), edge * (d + 0.081), 0.066, 12)
            rod(s, "steel", edge * 37.33, edge * 37.461, 0.039, 10)
    # Mirror the complete pleating, wiring and support pattern as a linked copy.
    part = finish(s, "solar-fan-right", parent, (5.224, 12.97, 9.522), pleats=7, cells=count)
    other = linked(part, parent, "solar-fan-left")
    other.location.x = -5.224
    other.scale.x = -1


def cruise_mounts(parent):
    s = skin()
    for d in (-1, 1):
        hub = Vector((5.224 * d, 12.97, 9.522))
        axis = Vector((0.853 * d, 0, 0.522))
        for key, left, right, r in (
            ("pica", -0.756, 0.125, 0.851),
            ("engine-alloy", 0.097, 0.144, 0.816),
            ("seal", 0.131, 0.225, 0.734),
            ("titanium", 0.218, 0.289, 0.685),
            ("carbon-satin", 0.278, 0.671, 0.609),
        ):
            rod(s, key, hub + axis * left, hub + axis * right, r, 64)
        for j in range(24):
            a = j * tau / 24
            p = hub + 0.766 * (Vector((0, cos(a), 0)) + Vector((-0.522 * d, 0, 0.853)) * sin(a))
            rod(s, "brushed-aluminium", p + axis * 0.122, p + axis * 0.16, 0.046, 6)
        for sign in (-1, 1):
            p = hub + Vector((0.434 * d, sign * 0.316, 0.298))
            q = hub + Vector((1.02 * d, 0.389 * sign + 0.182, 0.598 + 0.116 * sign))
            brace(s, "carbon-satin", p, q, 0.231, 0.187, pi / 2)
            pipe(
                s,
                "titanium",
                [
                    hub + Vector((0.25 * d, 0.411 * sign, 0.429)),
                    p + Vector((0.44 * d, 0.086 * sign, 0.094)),
                    q,
                ],
                0.044,
                10,
            )
        plate(s, "carbon", 0, -12.887, 9.415, 0.766, 0.54, 0.846, 0.124, 5.199 * d)
    finish(s, "solar-drive-collars", parent)


def cruise_ship(root):
    root["lengthMetres"] = 49.5
    root["beamMetres"] = 17
    # Nose towards -Y, the passenger windows on top. This is the complete
    # ship in flight without the 42-engine booster or any ground support.
    attitude = node("cruise-attitude", root, (0, 18.71, 6), pi)
    attitude.rotation_euler.x = -pi / 2
    ship = transport_ship(attitude, 0)
    # The lower lip of the black shield runs past the white collar in
    # the on-orbit artwork. Keep the forward outlets exposed.
    s = skin()
    for side in ("outside", "inside"):
        rows = []
        for t in circle(0, 1, 6):
            row = []
            for a in circle(0.464 * pi, 1.536 * pi, 116):
                limit = max(0, min(1, (abs(a - pi) - 0.253 * pi) / (0.283 * pi)))
                z = 0.256 + 3.83 * (limit * limit * (3 - 2 * limit))
                row.append(
                    radial(a, 5.905 + 0.073 * t - (0.085 if side == "inside" else 0), z + (5.014 - z) * t)
                )
            rows.append(row)
        loft(
            s,
            "pica" if side == "outside" else "pica-lip",
            rows if side == "outside" else rows[::-1],
            closed=False,
        )
        if side == "outside":
            tube(s, "pica-lip", rows[0], 0.046, 9)
            for j in (0, -1):
                tube(s, "tile-gasket", [row[j] for row in rows], 0.036, 8)
    turn(s, "white-gel", [(5.811, 4.079), (5.933, 4.074), (5.983, 5.042)], 91, arc=(-0.469 * pi, 0.469 * pi))
    finish(s, "cruise-engine-shroud", ship)
    cruise_mounts(root)
    cruise_fan(root)
