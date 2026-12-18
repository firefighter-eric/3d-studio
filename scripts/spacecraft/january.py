"""Segmented pressings and fittings shared by the two January 2020 test tanks."""

finishes.update(
    {
        "early-cold": ("c9cbd0", 0.851, 0.218),
        "early-line": ("646469", 0.802, 0.327),
        "early-shine": ("c8c5bf", 0.892, 0.203),
        "early-blue": ("a6afb9", 0.895, 0.251),
        "early-brown": ("8d776a", 0.771, 0.399),
        "early-hot": ("55473c", 0.756, 0.403),
        "early-dark": ("2a2828", 0.627, 0.387),
        "early-plate": ("211f20", 0.771, 0.346),
        "early-inner": ("71757b", 0.861, 0.455),
        "early-grip": ("ab3327", 0.54, 0.409),
        "early-end": ("888689", 0.783, 0.253),
    }
)


def early_pressing(parent, label, points, count, offset=0, below=False, stitches=False):
    group = node(label, parent)
    s = skin()
    step = tau / count
    keys = ("early-cold", "early-shine") if not below else ("early-end", "test-grey")
    for j in range(2):
        start = j * step
        turn(s, keys[j], points, max(10, 240 // count), arc=(start, start + step))
        sign = -1 if below else 1
        run = [radial(start, r + 0.004, z + 0.006 * sign) for r, z in points if r > 0.05]
        tube(s, "early-line", run, 0.016, 9)
        tube(
            s,
            "test-weld",
            [radial(start, r + 0.012, z + 0.009 * sign) for r, z in points if r > 0.05],
            0.011,
            8,
        )
        if not stitches or j:
            continue
        for k in range(1, len(points)):
            r, z = points[k - 1]
            end, high = points[k]
            length = sqrt((r - end) ** 2 + (z - high) ** 2)
            n = max(1, int(length / 0.078))
            for i in range(n):
                t = (i + 0.5) / n
                size = r + (end - r) * t
                if size < 0.82:
                    continue
                h = z + (high - z) * t
                for d in (-1, 1):
                    p = radial(start, size - 0.019, h - sign * 0.021, 0.047 * d)
                    q = radial(start, size + 0.013, h + sign * 0.012, 0.047 * d)
                    rod(s, "early-brown", p, q, 0.017, 9)
    st = finish(s, label + "-1", group, az=offset)
    for i in range(1, count // 2):
        linked(st, group, label + "-" + str(i + 1)).rotation_euler.z = offset + step * 2 * i


def early_skirt(lower, base, height, phase):
    """A section of flat stock seen almost edge-on from the centre of the photograph."""
    plates = node("jan-flats", lower)
    s = skin()
    plate(s, "early-plate", 0, 4.571, base + height / 2, 0.029, height, 0.183, 0.004)
    for d in (-1, 1):
        plate(s, "early-brown", 0, 4.505, base + height / 2, 0.013, height - 0.012, 0.029, 0.004, 0.019 * d)
        for h in (0.103, 0.394, 0.702, 0.918):
            z = base + h * height
            plate(s, "test-weld", 0, 4.538, z, 0.091, 0.024, 0.083, 0.004, d * 0.041)
            bolt(s, "early-line", 0, 4.557, z, 0.013, 0.031, 0.069 * d)
    first = finish(s, "jan-plate-1", plates)
    for j in range(60):
        a = phase + (j + 0.25) * tau / 60
        # Leave a gap on either side of each service boss.
        if j % 15 == 0:
            a += 0.037
        if j % 15 == 7:
            a -= 0.037
        part = first if not j else linked(first, plates, "jan-plate-" + str(j + 1))
        part.rotation_euler.z = a


def early_ports(lower, z, phase):
    ports = node("jan-ports", lower)
    s = skin()
    for r, at, key in (
        (0.191, 4.518, "early-brown"),
        (0.142, 4.526, "early-hot"),
        (0.124, 4.533, "early-dark"),
        (0.088, 4.54, "shadow"),
    ):
        bolt(s, key, 0, at - 0.044, z, r, 0.044, n=56)
    angles = circle(0, tau, 60)[:-1]
    rows = [(0.094, 4.509), (0.085, 4.667), (0.081, 4.675), (0.073, 4.677), (0.068, 4.672), (0.069, 4.531)]
    loft(s, "early-brown", [[(r * cos(t), -y, z + r * sin(t)) for t in angles] for r, y in rows])
    first = finish(s, "jan-port-1", ports, az=phase)
    for i in range(1, 8):
        linked(first, ports, "jan-port-" + str(i + 1)).rotation_euler.z = phase + tau * i / 8
